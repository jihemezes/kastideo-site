// Adresses courtes de téléchargement : /tv, /tv32, /tvu (et /tv64, alias de /tv) et /dl/*.
// Le Worker ne sert que ces chemins (voir run_worker_first dans wrangler.jsonc) ;
// tout le reste est servi directement par les fichiers statiques de public/.
// Les boutons de téléchargement du site pointent tous ici : le lien marche donc même sans
// JavaScript, et il vise toujours le fichier de la dernière version qui existe vraiment.
//
// Recherche du fichier, dans l'ordre :
//   1. l'API GitHub (jusqu'à 3 pages de 100 releases), de la plus récente à la plus ancienne,
//      en prenant la première release de la bonne famille qui contient le fichier ;
//   2. à défaut (API limitée ou en panne) : le flux Atom des releases, en reconstruisant
//      l'adresse du fichier d'après les noms produits par les workflows, puis en vérifiant
//      qu'elle existe avant de rediriger ;
//   3. à défaut : la page du site correspondante (jamais de lien mort).

const REPO = 'jihemezes/kastideo';
const API = (page) => 'https://api.github.com/repos/' + REPO + '/releases?per_page=100&page=' + page;
const ATOM = 'https://github.com/' + REPO + '/releases.atom';
const DOWNLOAD = 'https://github.com/' + REPO + '/releases/download/';

// chemin -> [famille de version, motif du nom de fichier, page de repli, nom du fichier d'après la version (ou null)]
const ROUTES = {
  '/tv':                  ['android', /android-arm64-v8a\.apk$/,   '/android', (v) => `Kastideo-${v}-android-arm64-v8a.apk`],  // le plus léger
  '/tv64':                ['android', /android-arm64-v8a\.apk$/,   '/android', (v) => `Kastideo-${v}-android-arm64-v8a.apk`],  // alias de /tv
  '/tv32':                ['android', /android-armeabi-v7a\.apk$/, '/android', (v) => `Kastideo-${v}-android-armeabi-v7a.apk`],
  '/tvu':                 ['android', /android-universal\.apk$/,   '/android', (v) => `Kastideo-${v}-android-universal.apk`],
  '/dl/android':          ['android', /android-arm64-v8a\.apk$/,   '/android', (v) => `Kastideo-${v}-android-arm64-v8a.apk`],
  '/dl/android-arm64':    ['android', /android-arm64-v8a\.apk$/,   '/android', (v) => `Kastideo-${v}-android-arm64-v8a.apk`],
  '/dl/android-v7a':      ['android', /android-armeabi-v7a\.apk$/, '/android', (v) => `Kastideo-${v}-android-armeabi-v7a.apk`],
  '/dl/android-x86_64':   ['android', /android-x86_64\.apk$/,      '/android', (v) => `Kastideo-${v}-android-x86_64.apk`],
  '/dl/android-universal':['android', /android-universal\.apk$/,   '/android', (v) => `Kastideo-${v}-android-universal.apk`],
  '/dl/mac':              ['mac',     /^Kastideo-[\d.]+\.dmg$/,    '/mac',     (v) => `Kastideo-${v}.dmg`],
  '/dl/windows':          ['desktop', /windows-x64-setup\.exe$/,   '/windows', (v) => `Kastideo-${v}-windows-x64-setup.exe`],
  '/dl/windows-zip':      ['desktop', /windows-x64\.zip$/,         '/windows', (v) => `Kastideo-${v}-windows-x64.zip`],
  '/dl/linux':            ['desktop', /linux-x86_64\.AppImage$/,   '/linux',   (v) => `Kastideo-${v}-linux-x86_64.AppImage`],
  '/dl/linux-arm':        ['desktop', /linux-aarch64\.AppImage$/,  '/linux',   (v) => `Kastideo-${v}-linux-aarch64.AppImage`],
  '/dl/deb':              ['desktop', /ubuntu24\.04_amd64\.deb$/,  '/linux',   null],
  '/dl/deb22':            ['desktop', /ubuntu22\.04_amd64\.deb$/,  '/linux',   null],
};

// Même règle que public/site.js : la famille se lit dans l'étiquette de la release.
export function family(tag) {
  if (/-desktop\d*$/.test(tag)) return 'desktop';
  if (/-android\d*$/.test(tag)) return 'android';
  if (/^v\d+\.\d+\.\d+$/.test(tag)) return 'mac';
  return null;
}

export function findAsset(releases, fam, re) {
  for (const r of releases) {                 // l'API liste du plus récent au plus ancien
    if (r.draft || family(r.tag_name) !== fam) continue;
    const a = (r.assets || []).find((x) => re.test(x.name));
    if (a) return a.browser_download_url;
  }
  return null;
}

// Étiquettes du flux Atom, de la plus récente à la plus ancienne.
export function atomTags(xml) {
  const tags = [];
  const re = /<link[^>]+href="https:\/\/github\.com\/[^"]+\/releases\/tag\/([^"]+)"/g;
  let m;
  while ((m = re.exec(xml))) tags.push(decodeURIComponent(m[1]));
  return tags;
}

function redirect(url, status) {
  return new Response(null, { status, headers: { Location: url, 'Cache-Control': 'no-store' } });
}

async function fromApi(fam, re) {
  for (let page = 1; page <= 3; page++) {
    const res = await fetch(API(page), {
      headers: { 'User-Agent': 'kastideo-site', Accept: 'application/vnd.github+json' },
      cf: { cacheTtl: 300, cacheEverything: true },
    });
    if (!res.ok) return null;
    const list = await res.json();
    const hit = findAsset(list, fam, re);
    if (hit) return hit;
    if (list.length < 100) return null;
  }
  return null;
}

async function fromAtom(fam, name) {
  if (!name) return null;
  const res = await fetch(ATOM, { headers: { 'User-Agent': 'kastideo-site' }, cf: { cacheTtl: 300, cacheEverything: true } });
  if (!res.ok) return null;
  const tags = atomTags(await res.text()).filter((t) => family(t) === fam).slice(0, 4);
  for (const tag of tags) {
    const url = DOWNLOAD + encodeURIComponent(tag) + '/' + name(tag.replace(/^v/, ''));
    const head = await fetch(url, { method: 'HEAD', redirect: 'manual', headers: { 'User-Agent': 'kastideo-site' } });
    if (head.status === 302 || head.status === 200) return url;   // le fichier existe
  }
  return null;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, '') || '/';
    const route = ROUTES[path.toLowerCase()];
    if (!route) return env.ASSETS.fetch(request);

    let target = null;
    try { target = await fromApi(route[0], route[1]); } catch (e) { /* repli ci-dessous */ }
    if (!target) { try { target = await fromAtom(route[0], route[3]); } catch (e) { /* repli ci-dessous */ } }

    // Dernier recours : la page du site, qui garde un lien vers toutes les versions.
    return target ? redirect(target, 302) : redirect(url.origin + route[2], 302);
  },
};

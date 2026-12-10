# kastideo-site

Site statique de Kastideo (kastideo.com). Aucune étape de compilation.

## Contenu

- `public/` : le site publié.
  - `index.html` (accueil), `confidentialite.html`, `mentions-legales.html`
  - `site.css`, `site.js` : styles et script partagés (bascule français / anglais, bouton Copier)
  - `fonts/` : polices Nunito et Inter, hébergées sur le site (licence OFL), aucune requête vers Google
  - `TMDB-blue_square_1.svg` : logo TMDB (mention obligatoire)
  - `_headers` : en-têtes de sécurité et cache (Cloudflare)
- `wrangler.jsonc` : configuration Cloudflare (le dossier `public/` est servi tel quel).
- `src/worker.js` : Worker minimal, appelé seulement pour les adresses courtes `/tv` (arm64), `/tv32` (armeabi-v7a), `/tvu` (universal) et `/dl/*` (`/tv64` reste un alias de `/tv`) (mac, windows, windows-zip, linux, linux-arm, deb, deb22). Il lit les releases GitHub et redirige (302) vers le fichier de la dernière version ; si GitHub ne répond pas ou si le fichier manque, il renvoie vers la page de téléchargement. Les motifs de noms de fichiers doivent rester alignés avec `public/site.js`.

## Branches

- `main` : production (kastideo.com).
- Autres branches : aperçus Cloudflare, protégés par Cloudflare Access.

## Statistiques

Cloudflare Web Analytics (gratuit, sans cookie). Si l'activation automatique de Cloudflare n'est pas utilisée, renseigner `ANALYTICS_TOKEN` en haut de `public/site.js`.

## Téléchargements

Les boutons pointent vers la page des versions de github.com/jihemezes/kastideo : `releases/latest` pour le Mac, `releases` pour Windows, Linux et Android.

## Pages générées (français à la racine, anglais sous /en/)

Toutes les pages HTML sont **générées** par `python3 tools/build_pages.py` : une page par langue, avec balises `hreflang`, adresses canoniques, Open Graph, données structurées JSON-LD et `sitemap.xml`.
Ne modifiez pas les `.html` de `public/` à la main. Les sources sont :

- `tools/src/index.body.html` : corps de l'accueil, bilingue (attributs `data-fr` / `data-en`) ;
- `tools/pages_features.py`, `pages_versions.py`, `pages_other.py`, `pages_seo.py`, `pages_legal.py`, `pages_guides.py` (guides pratiques et page Nouveautés) : textes FR et EN des autres pages ;
- `tools/seo.py` : titre et description de référencement de chaque page, dans les deux langues ;
- `tools/illustrations.py` : schémas SVG des pages de fonctions.

Les images de partage `public/og-fr.jpg` et `og-en.jpg` se régénèrent avec `python3 tools/make_og.py` (Playwright).
Cloudflare sert les pages sans `.html` (`/direct`, `/en/direct`) : les adresses canoniques et le plan du site utilisent ces formes.

## Liens de téléchargement

`public/site.js` interroge l'API GitHub (`/repos/jihemezes/kastideo/releases`) pour retrouver, par famille (Mac `vX.Y.Z`, Windows et Linux `-desktopN`, Android `-androidN`), la dernière version et le fichier correspondant. En cas d'échec, les liens statiques vers la page des versions restent actifs. Le domaine `api.github.com` est autorisé dans `public/_headers` (`connect-src`).

## Nouveautés, guides et démonstration

- `/nouveautes` : liste des versions lue au chargement sur l'API GitHub (notes rendues sans innerHTML), avec repli vers la page des versions.
- Guides (`guide-*.html`) : rédigés à partir de l'aide de l'application ; à relire quand l'aide change.
- `tools/demo/demo-kastideo.m3u` et `verifier-m3u.sh` : playlist de démonstration (chaînes publiques) pour les captures d'écran ; le script retire les flux hors service.
- Images : `backdrop.webp` (fond flou), `icon-112.png` (en-tête), `og-fr.jpg` / `og-en.jpg` (partage). Régénérer les images de partage avec `python3 tools/make_og.py`.
- Captures réelles : `public/img/app-*.webp` (playlist de démo, interface en français), déclarées dans `SHOTS` de `tools/build_pages.py`. Aucune capture ne doit montrer une source personnelle.
- Historique des versions (`tools/history.py`) : une ligne par version X.Y (les X.Y.n sont regroupées), à compléter à chaque nouvelle version X.Y. La dernière version est lue en direct sur GitHub.

## Recherche

Loupe dans le menu (raccourci `/` ou Ctrl/Cmd+K). `tools/build_pages.py` génère `public/search-fr.json` et `public/search-en.json` (une entrée par section h1/h2 de chaque page, avec ancre) ; `public/site.js` (`initSearch`) les charge à l'ouverture. Ces fichiers sont régénérés à chaque `python3 tools/build_pages.py` : ne pas les éditer à la main.

## Bandeau et guides

- Le bandeau (`top_header()` dans `tools/build_pages.py`) est commun à toutes les pages, accueil compris (`<!--@@HEADER@@-->` dans `tools/src/index.body.html`) : verre dépoli collant, menu Guides (colonnes Installer / Configurer / Utiliser générées depuis `GUIDES` et `MENU_NAMES`), panneau mobile, bouton Télécharger. Comportement dans `initHeader()` de `public/site.js`.
- Chaque guide de `tools/pages_guides.py` / `tools/pages_guides2.py` porte une clé `cat` (`install`, `setup`, `use`) ; la page `/guides` est générée par `_guides_index()`. Pour ajouter un guide : l'ajouter à la liste, puis lui donner un nom court dans `MENU_NAMES` et une entrée dans `tools/seo.py`.

## Annoncer une nouveauté (autocollant d'accueil)

L'autocollant orange-rose et la pastille « Nouveau » en haut de la page d'accueil sont réglés dans `tools/highlight.py` (dictionnaire `HIGHLIGHT` : mot du haut, titre court, texte du bas, phrase de la pastille, lien, icône `phone`, `tv`, `apple` ou `star`, en français et en anglais). Pour une nouvelle annonce, modifier ce dictionnaire puis lancer `python3 tools/build_pages.py`. `HIGHLIGHT = None` retire tout. Sur mobile, seul l'autocollant (version compacte) est affiché.

## Liens de téléchargement

Tous les boutons `data-dl` sont réécrits à la génération (`DL_URLS` dans `tools/build_pages.py`) vers les adresses du Worker (`/dl/android-arm64`, `/dl/mac`, `/dl/windows`…). Le Worker (`src/worker.js`) cherche le fichier dans les releases GitHub (3 pages de 100, première release de la bonne famille qui contient le fichier), puis, si l'API est limitée, dans le flux Atom en vérifiant que le fichier existe, sinon renvoie vers la page du site. `public/site.js` ne modifie plus les liens : il n'affiche que la taille et la version. Un nouveau nom de fichier de release doit être ajouté dans `ROUTES` (worker), `ASSETS` (site.js) et `DL_URLS` (build).

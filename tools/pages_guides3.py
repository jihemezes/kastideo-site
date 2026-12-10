"""Guides : forcer l'IPv4 (erreur 520) et listes M3U publiques pour essayer. FR et EN.

Contenu tiré de CHANGELOG.md (1.19.7 à 1.19.9) et de l'aide de l'application (Dépannage).
"""

IPV4_FR = """    <h1>Erreur 520, chaîne qui ne démarre pas : forcer l'IPv4</h1>
    <p class="page-lead">Votre abonnement fonctionne ailleurs, mais une chaîne, la liste ou le guide échouent chez vous avec une erreur 520 ? Le réglage « Forcer IPv4 » règle souvent le problème. Voici pourquoi, et comment l'activer.</p>

    <h2 id="pourquoi">1. IPv4 et IPv6, en deux phrases</h2>
    <p>Les appareils se joignent par des adresses. L'IPv4 est l'ancien format (par exemple <code>192.0.2.10</code>), encore le plus répandu ; l'IPv6 est le format récent, plus long. Quand les deux existent, beaucoup d'appareils et de réseaux préfèrent l'IPv6, et c'est le cas du Mac.</p>
    <p>Or certains serveurs d'IPTV sont réglés d'abord pour l'IPv4 : en IPv6, ils répondent mal et renvoient une erreur <b>520</b> (ou une autre erreur 5xx), alors que le même abonnement fonctionne sur un autre appareil ou un autre réseau. Le besoin d'IPv4 vient de là : il n'est pas lié à Kastideo, mais à la façon dont votre fournisseur et votre réseau se parlent.</p>

    <h2 id="signes">2. Les signes qui doivent y faire penser</h2>
    <ul>
      <li>Une erreur <b>520</b> ou 5xx dans le journal de lecture, ou dans le message d'erreur de Kastideo.</li>
      <li>La liste ou le guide TV ne se chargent pas, alors que les mêmes identifiants marchent sur un téléphone en 4G ou chez un ami.</li>
      <li>Tout fonctionne sur un appareil et pas sur un autre, à la maison.</li>
    </ul>
    <p>Depuis la version 1.19.9, une erreur 5xx du fournisseur est annoncée comme telle, avec le conseil « Forcer IPv4 ».</p>

    <h2 id="activer">3. Activer « Forcer IPv4 »</h2>
    <p>Le réglage est désactivé par défaut. Il s'appelle <b>Forcer IPv4 pour joindre les fournisseurs</b> :</p>
    <ul>
      <li><b>Mac</b> : Réglages &gt; Général &gt; Lecture.</li>
      <li><b>iPhone et iPad</b> : Réglages &gt; Application &gt; Lecture.</li>
      <li><b>Apple TV, Windows, Linux, Android</b> : Réglages &gt; Lecture.</li>
      <li><b>Android TV</b> : menu Réglages, rubrique Lecture.</li>
    </ul>
    <p>Il prend effet aux prochaines connexions : rouvrez la chaîne ou actualisez la source.</p>

    <h2 id="effet">4. Ce que cela change, et ce que cela ne change pas</h2>
    <ul>
      <li>Kastideo se connecte alors <b>uniquement en IPv4</b> pour la liste, le relais de flux, la lecture, les téléchargements, les enregistrements et le guide.</li>
      <li>Les réglages réseau de votre appareil ne sont pas modifiés, et les autres applications ne sont pas touchées.</li>
      <li>Sur ordinateur, la lecture directe d'un film sans relais n'est pas concernée.</li>
    </ul>

    <h2 id="aussi">5. Ce que Kastideo fait déjà pour vous</h2>
    <ul>
      <li>Si le fournisseur refuse une chaîne, Kastideo réessaie jusqu'à 3 fois, après 2, 5 puis 9 secondes.</li>
      <li>Sur iPhone et iPad, si le réseau change (Wi-Fi vers 4G ou 5G) et coupe le direct, la chaîne est rouverte automatiquement.</li>
    </ul>

    <h2 id="encore">6. Si cela ne suffit pas</h2>
    <ul>
      <li>Coupez le VPN, qui peut changer la façon dont le serveur répond.</li>
      <li>Essayez un autre réseau (partage de connexion du téléphone) pour savoir si le problème vient de votre réseau ou du fournisseur.</li>
      <li>Si le réglage n'a rien changé, désactivez-le : il n'apporte rien quand le serveur est simplement en panne.</li>
      <li>Consultez le journal de lecture (voir <a href="fiabilite.html#journal">Rapide, stable et sobre</a>) et vérifiez que votre abonnement est actif auprès du fournisseur.</li>
    </ul>
    <p>Voir aussi : <a href="guide-xtream-codes.html">Ajouter un abonnement Xtream Codes</a>.</p>
"""

IPV4_EN = """    <h1>Error 520, channel will not start: force IPv4</h1>
    <p class="page-lead">Your subscription works elsewhere, but a channel, the list or the guide fails at home with a 520 error? The “Force IPv4” setting often fixes it. Here is why, and how to turn it on.</p>

    <h2 id="pourquoi">1. IPv4 and IPv6 in two sentences</h2>
    <p>Devices reach each other by addresses. IPv4 is the older format (for example <code>192.0.2.10</code>), still the most common; IPv6 is the newer, longer format. When both exist, many devices and networks prefer IPv6, and the Mac does.</p>
    <p>Some IPTV servers are set up for IPv4 first: over IPv6 they answer badly and return a <b>520</b> error (or another 5xx error), even though the same subscription works on another device or network. That is where the need for IPv4 comes from: it is not specific to Kastideo, it comes from how your provider and your network talk to each other.</p>

    <h2 id="signes">2. Signs to look for</h2>
    <ul>
      <li>A <b>520</b> or 5xx error in the playback log, or in Kastideo's error message.</li>
      <li>The list or TV guide will not load, while the same credentials work on a phone over 4G or at a friend's.</li>
      <li>Everything works on one device and not on another, at home.</li>
    </ul>
    <p>Since version 1.19.9, a 5xx error from the provider is reported as such, with the “Force IPv4” tip.</p>

    <h2 id="activer">3. Turn on “Force IPv4”</h2>
    <p>The setting is off by default. It is called <b>Force IPv4 to reach providers</b>:</p>
    <ul>
      <li><b>Mac</b>: Settings &gt; General &gt; Playback.</li>
      <li><b>iPhone and iPad</b>: Settings &gt; App &gt; Playback.</li>
      <li><b>Apple TV, Windows, Linux, Android</b>: Settings &gt; Playback.</li>
      <li><b>Android TV</b>: Settings menu, Playback section.</li>
    </ul>
    <p>It takes effect on the next connections: reopen the channel or refresh the source.</p>

    <h2 id="effet">4. What it changes, and what it does not</h2>
    <ul>
      <li>Kastideo then connects <b>over IPv4 only</b> for the list, the stream relay, playback, downloads, recordings and the guide.</li>
      <li>Your device's network settings are not modified, and other apps are not affected.</li>
      <li>On computers, direct playback of a movie without the relay is not covered.</li>
    </ul>

    <h2 id="aussi">5. What Kastideo already does for you</h2>
    <ul>
      <li>If the provider refuses a channel, Kastideo retries up to 3 times, after 2, 5 and 9 seconds.</li>
      <li>On iPhone and iPad, if the network changes (Wi-Fi to 4G or 5G) and cuts live TV, the channel reopens automatically.</li>
    </ul>

    <h2 id="encore">6. If that is not enough</h2>
    <ul>
      <li>Turn off the VPN, which can change how the server answers.</li>
      <li>Try another network (your phone's hotspot) to find out whether the problem comes from your network or from the provider.</li>
      <li>If the setting changed nothing, turn it off again: it does nothing when the server is simply down.</li>
      <li>Check the playback log (see <a href="fiabilite.html#journal">Fast, stable and frugal</a>) and make sure your subscription is active with the provider.</li>
    </ul>
    <p>See also: <a href="guide-xtream-codes.html">Add an Xtream Codes subscription</a>.</p>
"""

PL = "https://iptv-org.github.io/iptv/"
_ROWS = [("France", "France", "countries/fr.m3u"), ("Anglais", "English", "languages/eng.m3u"),
         ("Allemand", "German", "languages/deu.m3u"), ("Italien", "Italian", "languages/ita.m3u"),
         ("Espagnol", "Spanish", "languages/spa.m3u")]


def _table(lang):
    i = 0 if lang == "fr" else 1
    head = ("Liste", "Adresse à coller dans Kastideo") if lang == "fr" else ("List", "Address to paste into Kastideo")
    rows = "\n".join(f'          <tr><td>{r[i]}</td><td><code>{PL}{r[2]}</code></td></tr>' for r in _ROWS)
    label = "Listes M3U" if lang == "fr" else "M3U lists"
    return (f'    <div class="table-wrap" role="region" aria-label="{label}" tabindex="0">\n'
            f'      <table class="ver-table">\n        <thead><tr><th>{head[0]}</th><th>{head[1]}</th></tr></thead>\n'
            f'        <tbody>\n{rows}\n        </tbody>\n      </table>\n    </div>\n')


M3U_FR = f"""    <h1>Des listes M3U publiques pour essayer Kastideo</h1>
    <p class="page-lead">Pas encore d'abonnement ? Des listes communautaires de chaînes en accès libre existent : voici où les trouver et comment les ajouter, avec les précautions qui s'imposent.</p>
    <div class="callout"><b class="label">À savoir avant de commencer</b><p>Kastideo ne fournit aucune chaîne. Ces listes sont tenues par un projet indépendant, le dépôt <a href="https://github.com/iptv-org/iptv" target="_blank" rel="noopener">iptv-org/iptv</a> sur GitHub : elles ne contiennent que des adresses, aucune vidéo. Kastideo n'est lié à ce projet d'aucune façon et ne garantit ni la disponibilité ni la légalité des flux. Vous restez responsable de vérifier que leur usage est légal dans votre pays et de respecter les droits des ayants droit.</p></div>

    <h2 id="catalogue">1. Le catalogue des listes</h2>
    <p>Le projet publie plusieurs versions de ses listes, classées par catégorie, par langue ou par zone de diffusion (pays, région, ville). Tout est décrit sur la page <a href="https://github.com/iptv-org/iptv/blob/master/PLAYLISTS.md" target="_blank" rel="noopener">PLAYLISTS.md</a> du dépôt.</p>

    <h2 id="listes">2. Cinq listes pour commencer</h2>
    <p>Pour la France et quatre langues très demandées :</p>
{_table("fr")}
    <p>Il existe aussi des listes qui regroupent tout par pays, par langue ou par catégorie : <code>{PL}index.country.m3u</code>, <code>{PL}index.language.m3u</code> et <code>{PL}index.category.m3u</code>. Elles sont très volumineuses : commencez plutôt par une liste de votre pays ou de votre langue.</p>

    <h2 id="ajouter">3. Les ajouter dans Kastideo</h2>
    <ol>
      <li>Copiez l'adresse de la liste choisie.</li>
      <li>Dans Kastideo : <b>Réglages</b> &gt; <b>Sources</b> &gt; <b>Ajouter une source</b>, puis choisissez <b>Playlist M3U</b>.</li>
      <li>Collez l'adresse et cliquez sur <b>Ajouter</b>.</li>
    </ol>
    <p>Pas à pas, sur chaque plateforme : <a href="guide-m3u.html">Lire une playlist M3U</a>. Sur iPhone, iPad et Apple TV, le bouton <b>Essayer la démo</b> propose aussi une liste de vidéos libres de droits.</p>

    <h2 id="limites">4. Ce qu'il faut attendre de ces listes</h2>
    <ul>
      <li>Ce sont des flux publics : certains ne marchent plus, d'autres changent d'adresse ou sont limités à un pays. C'est normal.</li>
      <li>La qualité et le nombre de chaînes varient beaucoup d'une liste à l'autre.</li>
      <li>Les listes sont mises à jour par leurs auteurs : actualisez la source de temps en temps pour récupérer les changements.</li>
      <li>Une chaîne ne démarre pas ? Essayez-en une autre avant de conclure à un problème, puis voyez <a href="guide-ipv4.html">Forcer l'IPv4</a> en cas d'erreur 520.</li>
      <li>Ne les utilisez pas pour contourner une restriction géographique ou un droit de diffusion.</li>
    </ul>
"""

M3U_EN = f"""    <h1>Public M3U lists to try Kastideo</h1>
    <p class="page-lead">No subscription yet? Community lists of freely available channels exist: here is where to find them and how to add them, with the precautions that apply.</p>
    <div class="callout"><b class="label">Good to know first</b><p>Kastideo provides no channels. These lists are maintained by an independent project, the <a href="https://github.com/iptv-org/iptv" target="_blank" rel="noopener">iptv-org/iptv</a> repository on GitHub: they contain only addresses, no video. Kastideo is not affiliated with this project in any way and guarantees neither the availability nor the legality of the streams. You remain responsible for checking that using them is legal in your country and for respecting rights holders.</p></div>

    <h2 id="catalogue">1. The catalogue of lists</h2>
    <p>The project publishes several versions of its lists, grouped by category, by language or by broadcast area (country, region, city). Everything is described on the repository's <a href="https://github.com/iptv-org/iptv/blob/master/PLAYLISTS.md" target="_blank" rel="noopener">PLAYLISTS.md</a> page.</p>

    <h2 id="listes">2. Five lists to start with</h2>
    <p>For France and four widely requested languages:</p>
{_table("en")}
    <p>There are also lists that gather everything by country, language or category: <code>{PL}index.country.m3u</code>, <code>{PL}index.language.m3u</code> and <code>{PL}index.category.m3u</code>. They are very large: start with a list for your country or language instead.</p>

    <h2 id="ajouter">3. Add them in Kastideo</h2>
    <ol>
      <li>Copy the address of the list you chose.</li>
      <li>In Kastideo: <b>Settings</b> &gt; <b>Sources</b> &gt; <b>Add a source</b>, then choose <b>M3U playlist</b>.</li>
      <li>Paste the address and click <b>Add</b>.</li>
    </ol>
    <p>Step by step, on each platform: <a href="guide-m3u.html">Play an M3U playlist</a>. On iPhone, iPad and Apple TV, the <b>Try the demo</b> button also offers a list of royalty-free videos.</p>

    <h2 id="limites">4. What to expect from these lists</h2>
    <ul>
      <li>These are public streams: some no longer work, others change address or are limited to one country. That is normal.</li>
      <li>Quality and the number of channels vary a lot from one list to another.</li>
      <li>The lists are updated by their authors: refresh the source from time to time to get the changes.</li>
      <li>A channel will not start? Try another one before concluding something is wrong, then see <a href="guide-ipv4.html">Force IPv4</a> for a 520 error.</li>
      <li>Do not use them to get around a geographic restriction or a broadcasting right.</li>
    </ul>
"""

GUIDES3 = [
    {"slug": "guide-ipv4", "cat": "use", "title_fr": "Erreur 520 : forcer l'IPv4", "title_en": "Error 520: force IPv4",
     "blurb_fr": "Pourquoi certains fournisseurs ont besoin de l'IPv4, et où activer le réglage.",
     "blurb_en": "Why some providers need IPv4, and where to turn the setting on.", "fr": IPV4_FR, "en": IPV4_EN},
    {"slug": "guide-listes-m3u-publiques", "cat": "setup", "title_fr": "Des listes M3U publiques pour essayer", "title_en": "Public M3U lists to try",
     "blurb_fr": "France, anglais, allemand, italien, espagnol : les adresses et les précautions.",
     "blurb_en": "France, English, German, Italian, Spanish: the addresses and the precautions.", "fr": M3U_FR, "en": M3U_EN},
]


WORLD_FR = """    <h1>Chaînes du monde : des milliers de chaînes gratuites, sans abonnement</h1>
    <p class="page-lead">Kastideo propose une source intégrée de chaînes de télévision gratuites du monde entier. Pas d'adresse à coller, pas de compte : on l'active en un clic.</p>
    <div class="callout"><b class="label">À savoir</b><p>La liste vient de la base libre <a href="https://github.com/iptv-org/iptv" target="_blank" rel="noopener">iptv-org</a>, tenue par une communauté indépendante : Kastideo n'est lié à ce projet d'aucune façon et ne garantit ni la disponibilité ni la légalité des flux. Vous restez responsable de vérifier que leur usage est légal dans votre pays.</p></div>

    <h2 id="activer">1. Activer la source</h2>
    <ul>
      <li><b>Mac, Windows, Linux, Android</b> : Réglages &gt; Sources, puis activez <b>Chaînes du monde</b>.</li>
      <li><b>iPhone et iPad</b> : Réglages &gt; Contenu.</li>
      <li><b>Apple TV</b> : Réglages.</li>
    </ul>
    <p>La tuile <b>Chaînes du monde</b> apparaît alors sur l'accueil (sur Mac, aussi dans la barre latérale ; sur Apple TV, dans l'onglet <b>Monde</b> ; sur téléphone Android, aussi dans l'onglet Plus ; sur Android TV, c'est la cinquième tuile). Sans aucune source, l'écran de bienvenue vous la propose directement.</p>

    <h2 id="ecran">2. L'écran Chaînes du monde</h2>
    <ul>
      <li><b>Pays avec drapeaux</b> (la France par défaut), <b>catégories</b> traduites et <b>langues</b>.</li>
      <li><b>Recherche</b> dans tous les pays à la fois.</li>
      <li><b>Favoris</b> : l'étoile ajoute la chaîne aux favoris du Direct. Sur télécommande, un appui long sur OK met en favori.</li>
      <li><b>Pastilles</b> de catégorie par pays, et logos des chaînes.</li>
    </ul>

    <h2 id="etat">3. En ligne ou hors ligne</h2>
    <p>La liste est testée chaque nuit, et Kastideo teste aussi sur votre appareil les chaînes affichées (résultat gardé 24 heures). Une pastille indique l'état : verte, grise ou orange. Les chaînes hors ligne sont masquées par défaut : le bouton <b>Hors ligne aussi</b> permet de les voir.</p>

    <h2 id="lecture">4. Regarder</h2>
    <ul>
      <li>Les chaînes du monde ont leur <b>propre lecteur</b>, indépendant de votre abonnement : un enregistrement en cours sur l'abonnement ne les bloque pas, et le zapping reste dans la liste du monde.</li>
      <li><b>Plein écran / mode cinéma</b> sur ordinateur : bouton du lecteur, double-clic ou F11 ; Échap revient à la liste.</li>
      <li><b>MultiVue</b> : les chaînes du monde y forment une source à part, jusqu'à 4 écrans.</li>
      <li><b>Pause et différé</b> sur les directs HLS (Mac, iPhone, iPad et Apple TV) lorsque le flux s'y prête.</li>
    </ul>

    <h2 id="limites">5. Ce qu'il faut attendre</h2>
    <ul>
      <li>Ce sont des flux publics : certains ne marchent plus, d'autres sont réservés à un pays. C'est normal.</li>
      <li>Une chaîne ne démarre pas ? Essayez-en une autre, puis voyez <a href="guide-ipv4.html">Forcer l'IPv4</a> en cas d'erreur 520.</li>
      <li>Ne les utilisez pas pour contourner une restriction géographique ou un droit de diffusion.</li>
    </ul>
    <p>Voir aussi : <a href="guide-listes-m3u-publiques.html">Des listes M3U publiques pour essayer</a>, <a href="guide-m3u.html">Lire une playlist M3U</a>.</p>
"""

WORLD_EN = """    <h1>World channels: thousands of free channels, no subscription</h1>
    <p class="page-lead">Kastideo offers a built-in source of free TV channels from all over the world. No address to paste, no account: you turn it on with one click.</p>
    <div class="callout"><b class="label">Good to know</b><p>The list comes from the open <a href="https://github.com/iptv-org/iptv" target="_blank" rel="noopener">iptv-org</a> database, maintained by an independent community: Kastideo is not affiliated with this project in any way and guarantees neither the availability nor the legality of the streams. You remain responsible for checking that using them is legal in your country.</p></div>

    <h2 id="activer">1. Turn the source on</h2>
    <ul>
      <li><b>Mac, Windows, Linux, Android</b>: Settings &gt; Sources, then turn on <b>World channels</b>.</li>
      <li><b>iPhone and iPad</b>: Settings &gt; Content.</li>
      <li><b>Apple TV</b>: Settings.</li>
    </ul>
    <p>The <b>World channels</b> tile then appears on the home screen (on Mac, also in the sidebar; on Apple TV, in the <b>World</b> tab; on Android phones, also in the More tab; on Android TV, it is the fifth tile). With no source at all, the welcome screen offers it directly.</p>

    <h2 id="ecran">2. The World channels screen</h2>
    <ul>
      <li><b>Countries with flags</b> (France by default), translated <b>categories</b> and <b>languages</b>.</li>
      <li><b>Search</b> across all countries at once.</li>
      <li><b>Favourites</b>: the star adds the channel to your Live favourites. With a remote, a long press on OK makes it a favourite.</li>
      <li><b>Category badges</b> per country, and channel logos.</li>
    </ul>

    <h2 id="etat">3. Online or offline</h2>
    <p>The list is tested every night, and Kastideo also tests the channels shown on your device (the result is kept for 24 hours). A badge shows the state: green, grey or orange. Offline channels are hidden by default: the <b>Offline too</b> button shows them.</p>

    <h2 id="lecture">4. Watching</h2>
    <ul>
      <li>World channels have their <b>own player</b>, independent of your subscription: a recording in progress on the subscription does not block them, and channel surfing stays within the world list.</li>
      <li><b>Full screen / cinema mode</b> on computers: player button, double-click or F11; Esc returns to the list.</li>
      <li><b>MultiView</b>: world channels form a separate source there, up to 4 screens.</li>
      <li><b>Pause and time-shift</b> on HLS live streams (Mac, iPhone, iPad and Apple TV) when the stream allows it.</li>
    </ul>

    <h2 id="limites">5. What to expect</h2>
    <ul>
      <li>These are public streams: some no longer work, others are limited to one country. That is normal.</li>
      <li>A channel will not start? Try another one, then see <a href="guide-ipv4.html">Force IPv4</a> for a 520 error.</li>
      <li>Do not use them to get around a geographic restriction or a broadcasting right.</li>
    </ul>
    <p>See also: <a href="guide-listes-m3u-publiques.html">Public M3U lists to try</a>, <a href="guide-m3u.html">Play an M3U playlist</a>.</p>
"""

GUIDES3.append({"slug": "guide-chaines-du-monde", "cat": "setup", "title_fr": "Chaînes du monde : TV gratuite sans abonnement",
                "title_en": "World channels: free TV with no subscription",
                "blurb_fr": "Une source intégrée de chaînes gratuites du monde entier : activation, écran, état en ligne.",
                "blurb_en": "A built-in source of free channels from around the world: turning it on, the screen, online status.",
                "fr": WORLD_FR, "en": WORLD_EN})

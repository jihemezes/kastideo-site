"""Pages par plateforme (Mac, Windows, Linux, Android, iPhone et iPad, Apple TV). Texte FR et EN.

Les boutons [data-dl] sont complétés par site.js avec les liens de la dernière version.
[data-ver="mac|desktop|android"] reçoit le numéro de version.
"""

REL = "https://github.com/jihemezes/kastideo/releases"

VERSIONS = [
    # --------------------------------------------------------------------- MAC
    {
        "slug": "mac",
        "title_fr": "Kastideo pour Mac",
        "title_en": "Kastideo for Mac",
        "blurb_fr": "La version stable : signée, vérifiée par Apple, mises à jour automatiques.",
        "blurb_en": "The stable version: signed, checked by Apple, automatic updates.",
        "tag": "stable",
        "desc": "Télécharger et installer Kastideo sur Mac : configuration requise, installation, mises à jour automatiques.",
        "fr": f"""    <h1>Kastideo pour Mac</h1>
    <p class="page-lead">La version de référence, celle où les nouveautés arrivent en premier. Version actuelle : <b data-ver="mac">…</b>.</p>
    <p class="actions"><a class="btn primary" data-dl="mac" href="{REL}/latest" target="_blank" rel="noopener">Télécharger pour Mac<small data-size="mac"></small></a></p>
    <p class="short-url">Adresse courte : <code>kastideo.com/dl/mac</code>. Dans un terminal : <code>curl -LJO https://kastideo.com/dl/mac</code></p>

    <h2 id="config">Configuration requise</h2>
    <ul>
      <li>macOS 14 Sonoma ou plus récent.</li>
      <li>Un processeur Apple (M1 à M4) ou Intel.</li>
    </ul>

    <h2 id="installer">Installer</h2>
    <ol>
      <li>Téléchargez le fichier <code>Kastideo-X.Y.Z.dmg</code> avec le bouton ci-dessus.</li>
      <li>Ouvrez-le et glissez Kastideo dans le dossier Applications.</li>
      <li>Lancez l'application. Elle est signée avec un certificat développeur Apple et vérifiée par Apple : macOS ne demande aucun contournement.</li>
    </ol>
    <p>Au premier lancement, ajoutez votre source (Xtream Codes, M3U, dossier ou serveur) dans les réglages : voir <a href="sources.html">Vos sources</a>.</p>

    <h2 id="maj">Mises à jour</h2>
    <p>Kastideo vérifie les mises à jour avec Sparkle, au démarrage. Un bandeau apparaît seulement quand vous ne regardez rien, jamais pendant un visionnage ni un enregistrement. L'installation est facultative et les mises à jour sont signées. Une option permet de recevoir aussi les versions bêta.</p>

    <h2 id="mac-seulement">Ce qui est propre au Mac</h2>
    <ul>
      <li>Enregistrements convertis en MP4, lisibles par QuickTime, l'iPhone et l'iPad.</li>
      <li>Synchronisation iCloud avec vos iPhone et iPad : sources, favoris, reprise de lecture, catégories et fiches corrigées, par un dossier d'iCloud Drive.</li>
      <li>Panneau Informations avec choix de la piste audio et des sous-titres.</li>
      <li>Mémoire tampon réglable : Rapide, Équilibré ou Stable.</li>
      <li>Envoi vers Apple TV par la recopie d'écran de macOS : voir <a href="cast.html">Envoyer à la télévision</a>.</li>
    </ul>
""",
        "en": f"""    <h1>Kastideo for Mac</h1>
    <p class="page-lead">The reference version, where new features arrive first. Current version: <b data-ver="mac">…</b>.</p>
    <p class="actions"><a class="btn primary" data-dl="mac" href="{REL}/latest" target="_blank" rel="noopener">Download for Mac<small data-size="mac"></small></a></p>
    <p class="short-url">Short address: <code>kastideo.com/dl/mac</code>. In a terminal: <code>curl -LJO https://kastideo.com/dl/mac</code></p>

    <h2 id="config">Requirements</h2>
    <ul>
      <li>macOS 14 Sonoma or later.</li>
      <li>An Apple processor (M1 to M4) or Intel.</li>
    </ul>

    <h2 id="installer">Installing</h2>
    <ol>
      <li>Download the <code>Kastideo-X.Y.Z.dmg</code> file with the button above.</li>
      <li>Open it and drag Kastideo into the Applications folder.</li>
      <li>Launch the app. It is signed with an Apple developer certificate and checked by Apple: macOS asks for no workaround.</li>
    </ol>
    <p>At first launch, add your source (Xtream Codes, M3U, folder or server) in the settings: see <a href="sources.html">Your sources</a>.</p>

    <h2 id="maj">Updates</h2>
    <p>Kastideo checks for updates with Sparkle, at launch. A banner appears only when you are not watching anything, never during viewing or recording. Installing is optional and updates are signed. An option also lets you receive beta versions.</p>

    <h2 id="mac-seulement">What is specific to Mac</h2>
    <ul>
      <li>Recordings converted to MP4, playable by QuickTime, iPhone and iPad.</li>
      <li>iCloud sync with your iPhone and iPad: sources, favourites, resume positions, categories and corrected pages, through an iCloud Drive folder.</li>
      <li>Information panel with audio track and subtitle selection.</li>
      <li>Adjustable buffer: Fast, Balanced or Stable.</li>
      <li>Casting to Apple TV through macOS screen mirroring: see <a href="cast.html">Casting to a TV</a>.</li>
    </ul>
""",
    },
    # ----------------------------------------------------------------- WINDOWS
    {
        "slug": "windows",
        "title_fr": "Kastideo pour Windows",
        "title_en": "Kastideo for Windows",
        "blurb_fr": "Aperçu : installateur sans droits administrateur, ou version portable.",
        "blurb_en": "Preview: installer with no administrator rights, or portable version.",
        "tag": "preview",
        "desc": "Télécharger et installer Kastideo sur Windows 10 ou 11 : installateur Setup.exe ou version portable, avertissement SmartScreen.",
        "fr": f"""    <h1>Kastideo pour Windows</h1>
    <p class="page-lead">Une version en aperçu : elle fonctionne bien, mais vos retours restent précieux. Version actuelle : <b data-ver="desktop">…</b>.</p>
    <p class="actions">
      <a class="btn primary" data-dl="win-setup" href="{REL}" target="_blank" rel="noopener">Installateur Setup.exe<small data-size="win-setup"></small></a>
      <a class="btn ghost" data-dl="win-zip" href="{REL}" target="_blank" rel="noopener">Version portable (.zip)<small data-size="win-zip"></small></a>
    </p>
    <p class="short-url">Adresses courtes : <code>kastideo.com/dl/windows</code> (installateur) et <code>kastideo.com/dl/windows-zip</code> (portable). Dans PowerShell : <code>Invoke-WebRequest https://kastideo.com/dl/windows -OutFile Kastideo-setup.exe</code></p>

    <h2 id="config">Configuration requise</h2>
    <ul><li>Windows 10 ou 11, 64 bits.</li></ul>

    <h2 id="installer">Installer</h2>
    <ol>
      <li>Téléchargez <code>Kastideo-…-windows-x64-setup.exe</code> et lancez-le. L'installation se fait pour votre compte, sans droits administrateur.</li>
      <li>Ou, sans installation : téléchargez <code>Kastideo-…-windows-x64.zip</code>, décompressez-le où vous voulez et lancez Kastideo.exe.</li>
    </ol>
    <div class="callout"><b class="label">Avertissement de Windows</b><p>L'application n'est pas encore signée : Windows affiche « Windows a protégé votre ordinateur ». Cliquez sur Informations complémentaires, puis sur Exécuter quand même. Le message ne revient pas ensuite.</p></div>

    <h2 id="maj">Mises à jour</h2>
    <p>Kastideo consulte les nouvelles versions au démarrage puis toutes les 12 heures. Quand une version est disponible, Installer et relancer télécharge et installe la mise à jour selon votre type d'installation (installateur ou version portable).</p>

    <h2 id="pc-seulement">Ce qui est propre à Windows</h2>
    <ul>
      <li>Enregistrements en MKV, avec répétition (tous les jours, du lundi au vendredi, chaque semaine).</li>
      <li>MultiVue avec choix de la disposition et groupes de chaînes mémorisés.</li>
      <li>ffmpeg est fourni, pour l'envoi vers un téléviseur : voir <a href="cast.html">Envoyer à la télévision</a>.</li>
      <li>Option de lancement à l'ouverture de session, pratique pour les enregistrements programmés.</li>
    </ul>
""",
        "en": f"""    <h1>Kastideo for Windows</h1>
    <p class="page-lead">A preview version: it works well, but your feedback remains valuable. Current version: <b data-ver="desktop">…</b>.</p>
    <p class="actions">
      <a class="btn primary" data-dl="win-setup" href="{REL}" target="_blank" rel="noopener">Setup.exe installer<small data-size="win-setup"></small></a>
      <a class="btn ghost" data-dl="win-zip" href="{REL}" target="_blank" rel="noopener">Portable version (.zip)<small data-size="win-zip"></small></a>
    </p>
    <p class="short-url">Short addresses: <code>kastideo.com/dl/windows</code> (installer) and <code>kastideo.com/dl/windows-zip</code> (portable). In PowerShell: <code>Invoke-WebRequest https://kastideo.com/dl/windows -OutFile Kastideo-setup.exe</code></p>

    <h2 id="config">Requirements</h2>
    <ul><li>Windows 10 or 11, 64-bit.</li></ul>

    <h2 id="installer">Installing</h2>
    <ol>
      <li>Download <code>Kastideo-…-windows-x64-setup.exe</code> and run it. Installation is per user, with no administrator rights.</li>
      <li>Or, with no installation: download <code>Kastideo-…-windows-x64.zip</code>, extract it wherever you like and run Kastideo.exe.</li>
    </ol>
    <div class="callout"><b class="label">Windows warning</b><p>The app is not signed yet: Windows shows “Windows protected your PC”. Click More info, then Run anyway. The message does not come back afterwards.</p></div>

    <h2 id="maj">Updates</h2>
    <p>Kastideo checks for new versions at launch and then every 12 hours. When one is available, Install and restart downloads and installs the update according to your installation type (installer or portable version).</p>

    <h2 id="pc-seulement">What is specific to Windows</h2>
    <ul>
      <li>MKV recordings, with repeat (every day, Monday to Friday, every week).</li>
      <li>MultiView with layout choice and saved channel groups.</li>
      <li>ffmpeg is included, for casting to a TV: see <a href="cast.html">Casting to a TV</a>.</li>
      <li>Option to launch at sign-in, handy for scheduled recordings.</li>
    </ul>
""",
    },
    # ------------------------------------------------------------------- LINUX
    {
        "slug": "linux",
        "title_fr": "Kastideo pour Linux",
        "title_en": "Kastideo for Linux",
        "blurb_fr": "Aperçu : paquets .deb pour Zorin OS et Ubuntu, AppImage pour les autres et le Raspberry Pi.",
        "blurb_en": "Preview: .deb packages for Zorin OS and Ubuntu, AppImage for others and Raspberry Pi.",
        "tag": "preview",
        "desc": "Installer Kastideo sur Linux : paquet .deb pour Zorin OS et Ubuntu 22.04 ou 24.04, AppImage pour les autres distributions et le Raspberry Pi.",
        "fr": f"""    <h1>Kastideo pour Linux</h1>
    <p class="page-lead">Une version en aperçu, en deux formats selon votre système. Version actuelle : <b data-ver="desktop">…</b>.</p>

    <h2 id="choisir">Quel fichier choisir</h2>
    <p>Deux commandes dans un terminal donnent la réponse : <code>lsb_release -d</code> pour la distribution et <code>uname -m</code> pour l'architecture.</p>
    <div class="dl-grid">
      <a class="dl" data-dl="deb22" href="{REL}" target="_blank" rel="noopener"><b>.deb, Zorin OS 17 · Ubuntu 22.04</b><span>ubuntu22.04_amd64</span><span class="short">Adresse courte : <code>kastideo.com/dl/deb22</code></span><small data-size="deb22"></small></a>
      <a class="dl" data-dl="deb24" href="{REL}" target="_blank" rel="noopener"><b>.deb, Zorin OS 18 · Ubuntu 24.04</b><span>ubuntu24.04_amd64</span><span class="short">Adresse courte : <code>kastideo.com/dl/deb</code></span><small data-size="deb24"></small></a>
      <a class="dl" data-dl="appimage-x86" href="{REL}" target="_blank" rel="noopener"><b>AppImage, PC 64 bits</b><span>linux-x86_64 (<code>uname -m</code> : x86_64)</span><span class="short">Adresse courte : <code>kastideo.com/dl/linux</code></span><small data-size="appimage-x86"></small></a>
      <a class="dl" data-dl="appimage-arm" href="{REL}" target="_blank" rel="noopener"><b>AppImage, Raspberry Pi 4 ou 5</b><span>linux-aarch64 (<code>uname -m</code> : aarch64, système 64 bits)</span><span class="short">Adresse courte : <code>kastideo.com/dl/linux-arm</code></span><small data-size="appimage-arm"></small></a>
    </div>
    <p class="short-url">Dans un terminal, par exemple : <code>curl -LJO https://kastideo.com/dl/linux</code> (AppImage PC 64 bits).</p>

    <h2 id="deb">Installer le paquet .deb</h2>
    <p>Double-cliquez sur le fichier, ou ouvrez un terminal dans le dossier Téléchargements :</p>
    <pre><code>sudo apt install ./kastideo_X.Y.Z_ubuntu22.04_amd64.deb</code></pre>
    <p>Remplacez le nom par celui du fichier téléchargé. Pour l'envoi vers un téléviseur, installez aussi ffmpeg :</p>
    <pre><code>sudo apt install ffmpeg</code></pre>

    <h2 id="appimage">Utiliser l'AppImage</h2>
    <ol>
      <li>Faites un clic droit sur le fichier, Propriétés, Permissions, et cochez Autoriser l'exécution comme un programme. Ou en terminal : <code>chmod +x Kastideo-…AppImage</code>.</li>
      <li>Double-cliquez dessus. ffmpeg est déjà inclus.</li>
      <li>S'il ne démarre pas, installez la bibliothèque FUSE : <code>sudo apt install libfuse2</code> (<code>libfuse2t64</code> sur Ubuntu 24.04 et Zorin OS 18).</li>
    </ol>

    <h2 id="maj">Mises à jour</h2>
    <p>Kastideo consulte les nouvelles versions au démarrage puis toutes les 12 heures. Installer et relancer s'adapte à votre type d'installation : pour un .deb, le nouveau paquet est téléchargé puis installé après votre accord.</p>
""",
        "en": f"""    <h1>Kastideo for Linux</h1>
    <p class="page-lead">A preview version, in two formats depending on your system. Current version: <b data-ver="desktop">…</b>.</p>

    <h2 id="choisir">Which file to choose</h2>
    <p>Two terminal commands give the answer: <code>lsb_release -d</code> for the distribution and <code>uname -m</code> for the architecture.</p>
    <div class="dl-grid">
      <a class="dl" data-dl="deb22" href="{REL}" target="_blank" rel="noopener"><b>.deb, Zorin OS 17 · Ubuntu 22.04</b><span>ubuntu22.04_amd64</span><span class="short">Short address: <code>kastideo.com/dl/deb22</code></span><small data-size="deb22"></small></a>
      <a class="dl" data-dl="deb24" href="{REL}" target="_blank" rel="noopener"><b>.deb, Zorin OS 18 · Ubuntu 24.04</b><span>ubuntu24.04_amd64</span><span class="short">Short address: <code>kastideo.com/dl/deb</code></span><small data-size="deb24"></small></a>
      <a class="dl" data-dl="appimage-x86" href="{REL}" target="_blank" rel="noopener"><b>AppImage, 64-bit PC</b><span>linux-x86_64 (<code>uname -m</code>: x86_64)</span><span class="short">Short address: <code>kastideo.com/dl/linux</code></span><small data-size="appimage-x86"></small></a>
      <a class="dl" data-dl="appimage-arm" href="{REL}" target="_blank" rel="noopener"><b>AppImage, Raspberry Pi 4 or 5</b><span>linux-aarch64 (<code>uname -m</code>: aarch64, 64-bit system)</span><span class="short">Short address: <code>kastideo.com/dl/linux-arm</code></span><small data-size="appimage-arm"></small></a>
    </div>
    <p class="short-url">In a terminal, for example: <code>curl -LJO https://kastideo.com/dl/linux</code> (64-bit PC AppImage).</p>

    <h2 id="deb">Installing the .deb package</h2>
    <p>Double-click the file, or open a terminal in the Downloads folder:</p>
    <pre><code>sudo apt install ./kastideo_X.Y.Z_ubuntu22.04_amd64.deb</code></pre>
    <p>Replace the name with that of the downloaded file. To cast to a TV, also install ffmpeg:</p>
    <pre><code>sudo apt install ffmpeg</code></pre>

    <h2 id="appimage">Using the AppImage</h2>
    <ol>
      <li>Right-click the file, Properties, Permissions, and tick Allow executing as a program. Or in a terminal: <code>chmod +x Kastideo-…AppImage</code>.</li>
      <li>Double-click it. ffmpeg is already included.</li>
      <li>If it does not start, install the FUSE library: <code>sudo apt install libfuse2</code> (<code>libfuse2t64</code> on Ubuntu 24.04 and Zorin OS 18).</li>
    </ol>

    <h2 id="maj">Updates</h2>
    <p>Kastideo checks for new versions at launch and then every 12 hours. Install and restart adapts to your installation type: for a .deb, the new package is downloaded then installed after your approval.</p>
""",
    },
    # ----------------------------------------------------------------- ANDROID
    {
        "slug": "android",
        "title_fr": "Kastideo pour Android et Android TV",
        "title_en": "Kastideo for Android and Android TV",
        "blurb_fr": "Aperçu : téléphone, tablette et téléviseur, télécommande prise en charge.",
        "blurb_en": "Preview: phone, tablet and TV, remote control supported.",
        "tag": "preview",
        "desc": "Installer Kastideo sur Android et Android TV : choix de l'APK, installation hors Google Play, gestes tactiles et télécommande.",
        "fr": f"""    <h1>Kastideo pour Android et Android TV</h1>
    <p class="page-lead">Sur téléphone, tablette ou téléviseur (Google TV, Chromecast avec Google TV, Nvidia Shield, téléviseurs Philips, Sony, TCL). Version actuelle : <b data-ver="android">…</b>.</p>
    <p class="new-note"><span class="new-pill">Nouveau</span> <a href="#telephone">Une interface faite pour les smartphones Android</a> : onglets en bas, lecture en arrière-plan, image dans l'image, mini-lecteur.</p>

    <h2 id="choisir">Quel APK choisir</h2>
    <div class="dl-grid">
      <a class="dl" data-dl="apk-arm64" href="{REL}" target="_blank" rel="noopener"><b>arm64-v8a</b><span>Appareil récent (cas le plus courant)</span><span class="short">Adresse courte : <code>kastideo.com/tv</code></span><small data-size="apk-arm64"></small></a>
      <a class="dl" data-dl="apk-v7a" href="{REL}" target="_blank" rel="noopener"><b>armeabi-v7a</b><span>Ancien appareil ou boîtier 32 bits</span><span class="short">Adresse courte : <code>kastideo.com/tv32</code></span><small data-size="apk-v7a"></small></a>
      <a class="dl" data-dl="apk-universal" href="{REL}" target="_blank" rel="noopener"><b>universal</b><span>Si vous hésitez (fichier plus gros)</span><span class="short">Adresse courte : <code>kastideo.com/tvu</code></span><small data-size="apk-universal"></small></a>
    </div>

    <h2 id="installer">Installer</h2>
    <p>Kastideo n'est pas sur Google Play : l'installation se fait à partir du fichier APK, sans modifier la sécurité de l'appareil.</p>
    <ol>
      <li>Téléchargez l'APK, puis ouvrez-le.</li>
      <li>Si Android bloque l'installation d'applications inconnues, touchez Paramètres et activez Autoriser depuis cette source pour l'application utilisée (Chrome, par exemple). Les autres restent bloquées.</li>
      <li>Confirmez l'installation. Si Play Protect affiche un avertissement, choisissez Installer quand même.</li>
    </ol>
    <p><b>Sur un téléviseur Android TV</b> : installez l'application gratuite Downloader et saisissez l'adresse de l'APK, ou copiez l'APK sur une clé USB et ouvrez-le avec un gestionnaire de fichiers, ou envoyez-le depuis un téléphone avec « Send Files to TV ».</p>

    <h2 id="telephone">Sur smartphone</h2>
    <p>Depuis la version 1.19.10, Kastideo a une interface pensée pour les écrans de téléphone (moins de 600 points de large). La tablette garde l'affichage large avec le menu ☰.</p>
    <ul>
      <li><b>Barre d'onglets en bas</b> : Accueil, Direct, Films, Séries et Plus (Favoris, Récents, Guide TV, MultiVue, YouTube, Enregistrements, Mes vidéos, Réglages, Aide).</li>
      <li><b>Lecture en arrière-plan</b> : la chaîne ou le film continue quand l'écran s'éteint ou que vous changez d'application, avec une notification (pause/lecture, arrêter). Réglage « Continuer la lecture en arrière-plan », activé par défaut.</li>
      <li><b>Image dans l'image</b> : quitter l'application pendant une lecture ouvre une petite fenêtre vidéo flottante, ou bouton ⧉ dans le lecteur.</li>
      <li><b>Mini-lecteur</b> au-dessus de la barre d'onglets pendant une lecture : un appui rouvre le lecteur, avec pause et arrêt.</li>
      <li><b>Lecteur adapté</b> : grands boutons sur deux lignes, bouton plein écran orange (il passe en paysage sans barres du système, un second appui revient en portrait), barre du direct différé compacte en portrait.</li>
      <li><b>Écrans retravaillés</b> : réglages, guide TV (grille qui défile avec les logos de chaîne figés), fiches de films et séries, accueil, fenêtres de dialogue et bandeau de mise à jour tiennent dans la largeur du téléphone.</li>
      <li><b>Vidéos du téléphone</b> : ajoutez celles de la galerie (Réglages &gt; Sources). Cast est pris en charge.</li>
    </ul>
    <p>Gestes dans le lecteur : un appui affiche la barre ; un double appui à gauche recule de 10 s, à droite avance de 30 s, au centre met en pause ; glisser verticalement règle le volume (à droite) ou la luminosité (à gauche). Un appui long sur une chaîne, un film ou un épisode ouvre le menu (favori, enregistrer, replay…). La version smartphone est une préversion : vos retours sont précieux.</p>

    <h2 id="telecommande">À la télécommande</h2>
    <p>Sur Android TV, tout se fait sans toucher l'écran : les flèches déplacent la sélection, OK valide et Retour revient en arrière. L'accueil, le guide TV, les réglages et les écrans de gestion sont conçus pour la télécommande, comme sur Apple TV.</p>
    <ul>
      <li><b>Direct</b> : l'interface TV s'ouvre par défaut. Haut et bas (ou Chaîne +/−) changent de chaîne, les chiffres saisissent un numéro, gauche ouvre la liste des chaînes.</li>
      <li><b>Guide TV</b> : une grille à parcourir à la télécommande, avec replay, enregistrement et alerte sur chaque émission.</li>
      <li><b>Films et séries</b> : l'interface Cinéma s'ouvre. OK met en pause, gauche et droite reculent de 10 s ou avancent de 30 s. Les touches Lecture/Pause et Avance/Retour rapide sont prises en charge.</li>
      <li><b>Barre d'options du lecteur</b> : OK ou Menu l'affiche. Piste audio, sous-titres (taille, couleur, position, décalage), vitesse, format d'image, épisode suivant, enregistrer, MultiVue, télécharger. Les sous-titres sont désactivés au démarrage par défaut.</li>
      <li><b>Styles d'affichage</b> : Classique, Cinéma ou TV, au choix dans les réglages.</li>
    </ul>

    <h2 id="tv-plus">Fonctions du téléviseur</h2>
    <ul>
      <li><b>Enregistrer</b> : choix du stockage (interne, USB ou carte SD), durée par défaut, format, suppression automatique et écran Enregistrements.</li>
      <li><b>MultiVue</b> : plusieurs chaînes à l'écran, avec une connexion par source.</li>
      <li><b>Vu / non vu</b> et option de qualité maximale.</li>
      <li><b>Mes vidéos</b> : dossiers du réseau avec des chemins SMB (par exemple <code>smb://NAS/Vidéos</code>).</li>
      <li><b>Contenu adulte</b> : code à 4 chiffres facultatif, valable sur Android, Windows et Linux.</li>
      <li><b>Son</b> : un diagnostic audio et le choix de la sortie (stéréo par défaut, multicanal automatique, Dolby ou DTS en passthrough), plus un volume propre au lecteur.</li>
      <li><b>Fiches</b> de films et séries plus riches, icône de téléchargement par épisode et « Télécharger la saison ».</li>
      <li><b>Configuration depuis le téléphone</b> : sources, clé TMDB et Mes vidéos se saisissent sur le téléphone plutôt qu'à la télécommande.</li>
      <li><b>Cinéma, « Voir tout »</b> : chaque rangée commence et finit par une vignette Voir tout, qui ouvre tous les contenus en grille avec un tri (ordre du fournisseur, A à Z, ajout récent, année). Au-delà de 25 catégories, une dernière rangée Toutes les catégories ouvre les autres.</li>
      <li><b>Titres longs</b> : le nom d'un bouton ou d'une ligne qui ne tient pas défile quand il est sélectionné, au lieu d'être coupé.</li>
      <li><b>Chaînes du monde</b> : une source gratuite intégrée (iptv-org), à activer dans Réglages &gt; Sources. Sur Android TV, c'est une tuile de l'accueil, avec un écran fait pour la télécommande. Voir <a href="guide-chaines-du-monde.html">Chaînes du monde</a>.</li>
      <li><b>Écran au lancement</b> au choix, et interrupteur pour activer ou désactiver une source d'un clic.</li>
      <li><b>Historiques</b> : dans les Réglages, vider les récents ou les vus et les reprises de lecture, sans toucher aux favoris ni aux sources.</li>
    </ul>

    <h2 id="differences">Ce qui change par rapport à l'ordinateur</h2>
    <ul>
      <li>La diffusion vers un téléviseur se fait en mode direct et ne gère pas les fichiers locaux : voir <a href="cast.html">Envoyer à la télévision</a>.</li>
      <li>Les enregistrements et téléchargements sont rangés dans le dossier de l'application (sur téléviseur, vous pouvez choisir le stockage interne, une clé USB ou une carte SD). Android peut interrompre une application en arrière-plan : gardez Kastideo ouvert et l'appareil branché pendant un enregistrement.</li>
      <li>Pas de lancement à l'ouverture de session. YouTube s'ouvre dans le navigateur de l'appareil.</li>
    </ul>

    <h2 id="maj">Mises à jour</h2>
    <p>Kastideo vous prévient quand une nouvelle version existe. Sur Android TV, la page de mise à jour se pilote à la télécommande. Tous les APK portent le même numéro de version : arm64, v7a, x86_64 et universal s'installent les uns par-dessus les autres, et la mise à jour intégrée choisit l'APK adapté au processeur de l'appareil. Vos réglages sont conservés.</p>

    <h2 id="depannage">Un souci ?</h2>
    <ul>
      <li>« Application non installée » : cela ne devrait plus arriver en mettant à jour par-dessus. Sinon, essayez l'APK universal, ou vérifiez qu'il reste de la place.</li>
      <li>Pas de son : ouvrez le diagnostic audio dans les réglages et essayez la sortie stéréo.</li>
      <li>Erreur 520 ou liste qui ne charge pas alors que l'abonnement marche ailleurs : activez « Forcer IPv4 » dans Réglages &gt; Lecture (voir <a href="guide-ipv4.html">Erreur 520 : forcer l'IPv4</a>).</li>
      <li>Le fichier ne s'ouvre pas : utilisez un gestionnaire de fichiers plutôt que le navigateur.</li>
      <li>Une chaîne ne démarre pas : coupez le VPN et consultez le Journal de lecture (voir <a href="fiabilite.html#journal">Rapide, stable et sobre</a>).</li>
    </ul>
""",
        "en": f"""    <h1>Kastideo for Android and Android TV</h1>
    <p class="page-lead">On phone, tablet or TV (Google TV, Chromecast with Google TV, Nvidia Shield, Philips, Sony and TCL TVs). Current version: <b data-ver="android">…</b>.</p>
    <p class="new-note"><span class="new-pill">New</span> <a href="#telephone">An interface made for Android smartphones</a>: bottom tabs, background playback, picture in picture, mini player.</p>

    <h2 id="choisir">Which APK to choose</h2>
    <div class="dl-grid">
      <a class="dl" data-dl="apk-arm64" href="{REL}" target="_blank" rel="noopener"><b>arm64-v8a</b><span>Recent device (the most common case)</span><span class="short">Short address: <code>kastideo.com/tv</code></span><small data-size="apk-arm64"></small></a>
      <a class="dl" data-dl="apk-v7a" href="{REL}" target="_blank" rel="noopener"><b>armeabi-v7a</b><span>Older device or 32-bit box</span><span class="short">Short address: <code>kastideo.com/tv32</code></span><small data-size="apk-v7a"></small></a>
      <a class="dl" data-dl="apk-universal" href="{REL}" target="_blank" rel="noopener"><b>universal</b><span>If unsure (larger file)</span><span class="short">Short address: <code>kastideo.com/tvu</code></span><small data-size="apk-universal"></small></a>
    </div>

    <h2 id="installer">Installing</h2>
    <p>Kastideo is not on Google Play: installation uses the APK file, without changing the device's security.</p>
    <ol>
      <li>Download the APK, then open it.</li>
      <li>If Android blocks installing unknown apps, tap Settings and enable Allow from this source for the app you are using (Chrome, for example). Others stay blocked.</li>
      <li>Confirm the installation. If Play Protect shows a warning, choose Install anyway.</li>
    </ol>
    <p><b>On an Android TV</b>: install the free Downloader app and type the APK address, or copy the APK onto a USB stick and open it with a file manager, or send it from a phone with “Send Files to TV”.</p>

    <h2 id="telephone">On a smartphone</h2>
    <p>Since version 1.19.10, Kastideo has an interface designed for phone screens (under 600 points wide). Tablets keep the wide layout with the ☰ menu.</p>
    <ul>
      <li><b>Bottom tab bar</b>: Home, Live, Movies, Series and More (Favourites, Recents, TV guide, MultiView, YouTube, Recordings, My videos, Settings, Help).</li>
      <li><b>Background playback</b>: the channel or movie keeps playing when the screen turns off or you switch apps, with a notification (play/pause, stop). The “Keep playing in the background” setting is on by default.</li>
      <li><b>Picture in picture</b>: leaving the app during playback opens a small floating video window, or use the ⧉ button in the player.</li>
      <li><b>Mini player</b> above the tab bar during playback: a tap reopens the player, with pause and stop.</li>
      <li><b>Adapted player</b>: large buttons on two rows, an orange full-screen button (it switches to landscape without system bars, a second tap returns to portrait), and a compact time-shift bar in portrait.</li>
      <li><b>Reworked screens</b>: settings, TV guide (scrolling grid with channel logos pinned), movie and series pages, home, dialogs and the update banner fit the phone's width.</li>
      <li><b>Videos on your phone</b>: add the ones in the gallery (Settings &gt; Sources). Cast is supported.</li>
    </ul>
    <p>Gestures in the player: a tap shows the bar; a double-tap on the left skips back 10 s, on the right forward 30 s, in the centre pauses; a vertical swipe sets volume (right) or brightness (left). A long press on a channel, movie or episode opens the menu (favourite, record, replay…). The smartphone version is a preview: your feedback is valuable.</p>

    <h2 id="telecommande">With a remote</h2>
    <p>On Android TV, everything works without touching the screen: arrows move the selection, OK confirms and Back goes back. The home screen, TV guide, settings and management screens are designed for the remote, as on Apple TV.</p>
    <ul>
      <li><b>Live TV</b>: the TV interface opens by default. Up and down (or Channel +/−) change channel, digits enter a number, left opens the channel list.</li>
      <li><b>TV guide</b>: a grid to browse with the remote, with replay, recording and alerts on each programme.</li>
      <li><b>Movies and series</b>: the Cinema interface opens. OK pauses, left and right skip back 10 s or forward 30 s. The remote's Play/Pause and fast-forward/rewind keys are supported.</li>
      <li><b>Player options bar</b>: OK or Menu shows it. Audio track, subtitles (size, colour, position, offset), speed, picture format, next episode, record, MultiView, download. Subtitles are off at start by default.</li>
      <li><b>Display styles</b>: Classic, Cinema or TV, chosen in settings.</li>
    </ul>

    <h2 id="tv-plus">TV features</h2>
    <ul>
      <li><b>Recording</b>: choice of storage (internal, USB or SD card), default duration, format, automatic deletion and a Recordings screen.</li>
      <li><b>MultiView</b>: several channels on screen, with one connection per source.</li>
      <li><b>Seen / unseen</b> and a maximum-quality option.</li>
      <li><b>My videos</b>: network folders with SMB paths (for example <code>smb://NAS/Videos</code>).</li>
      <li><b>Adult content</b>: optional 4-digit code, valid on Android, Windows and Linux.</li>
      <li><b>Sound</b>: an audio diagnostic and output choice (stereo by default, automatic multichannel, Dolby or DTS passthrough), plus a player-specific volume.</li>
      <li>Richer movie and series <b>pages</b>, a download icon per episode and “Download season”.</li>
      <li><b>Setup from your phone</b>: sources, TMDB key and My videos are entered on the phone rather than with the remote.</li>
      <li><b>Cinema, “See all”</b>: each row starts and ends with a See all tile, which opens every title in a grid with sorting (provider order, A to Z, recently added, year). Beyond 25 categories, a last All categories row opens the others.</li>
      <li><b>Long titles</b>: the name of a button or row that does not fit scrolls when selected, instead of being cut off.</li>
      <li><b>World channels</b>: a built-in free source (iptv-org), turned on in Settings &gt; Sources. On Android TV it is a home tile, with a screen made for the remote. See <a href="guide-chaines-du-monde.html">World channels</a>.</li>
      <li><b>Launch screen</b> of your choice, and a switch to turn a source on or off in one click.</li>
      <li><b>History</b>: in Settings, clear recents or watched marks and resume positions, without touching favourites or sources.</li>
    </ul>

    <h2 id="differences">What differs from the computer</h2>
    <ul>
      <li>Casting to a TV uses direct mode and does not handle local files: see <a href="cast.html">Casting to a TV</a>.</li>
      <li>Recordings and downloads are stored in the app's folder (on a TV you can choose internal storage, a USB stick or an SD card). Android may interrupt a background app: keep Kastideo open and the device plugged in during a recording.</li>
      <li>No launch at sign-in. YouTube opens in the device's browser.</li>
    </ul>

    <h2 id="maj">Updates</h2>
    <p>Kastideo tells you when a new version exists. On Android TV, the update page works with the remote. All APKs share the same version number: arm64, v7a, x86_64 and universal install over each other, and the built-in update picks the APK that matches the device's processor. Your settings are kept.</p>

    <h2 id="depannage">Trouble?</h2>
    <ul>
      <li>“App not installed”: this should no longer happen when updating over the old version. Otherwise, try the universal APK, or check there is enough free space.</li>
      <li>No sound: open the audio diagnostic in settings and try the stereo output.</li>
      <li>Error 520 or a list that will not load while the subscription works elsewhere: turn on “Force IPv4” in Settings &gt; Playback (see <a href="guide-ipv4.html">Error 520: force IPv4</a>).</li>
      <li>The file does not open: use a file manager rather than the browser.</li>
      <li>A channel does not start: turn off the VPN and check the playback log (see <a href="fiabilite.html#journal">Fast, stable and frugal</a>).</li>
    </ul>
""",
    },
    # --------------------------------------------------------------------- IOS
    {
        "slug": "ios",
        "title_fr": "Kastideo pour iPhone et iPad",
        "title_en": "Kastideo for iPhone and iPad",
        "blurb_fr": "En test via TestFlight, bientôt sur l'App Store nous l'espérons.",
        "blurb_en": "Being tested through TestFlight, hopefully soon on the App Store.",
        "tag": "preview",
        "desc": "Kastideo pour iPhone et iPad (iOS 17 ou plus récent) : en test via TestFlight, comment participer, ce que propose l'application, synchronisation iCloud.",
        "fr": """    <h1>Kastideo pour iPhone et iPad</h1>
    <p class="page-lead">Une application native pour iOS 17 ou plus récent. Elle est en test via TestFlight, le service d'Apple pour essayer une application avant sa publication. Nous espérons la voir bientôt sur l'App Store, sans date annoncée pour l'instant.</p>
    <div class="callout"><b class="label">Pas encore sur l'App Store</b><p>Pour l'instant, le seul moyen d'essayer Kastideo sur iPhone et iPad est TestFlight. Il n'y a aucun fichier à installer à la main.</p></div>

    <h2 id="participer">Participer au test</h2>
    <ol>
      <li>Écrivez à <code>contact@kastideo.com</code> en indiquant l'adresse e-mail de votre identifiant Apple et votre appareil (iPhone ou iPad). Vous recevez une invitation TestFlight.</li>
      <li>Installez l'application gratuite <b>TestFlight</b> depuis l'App Store.</li>
      <li>Ouvrez l'invitation, puis installez <b>Kastideo</b> depuis TestFlight.</li>
    </ol>
    <p>Les mises à jour arrivent aussi par TestFlight. Vos retours sont précieux : le journal de lecture se partage depuis Réglages &gt; À propos.</p>
    <p>Pas encore de source ? Le bouton <b>Essayer la démo</b> charge une playlist libre de droits pour découvrir l'application.</p>

    <h2 id="demarrer">Premier lancement</h2>
    <p>Lisez et acceptez l'avertissement, puis appuyez sur <b>Ajouter une source</b> (Xtream Codes ou liste M3U). Vous pouvez aussi importer votre configuration depuis un Mac, un PC ou un appareil Android : sources, favoris et catégories. Kastideo ne fournit aucune chaîne : le contenu vient de vos sources, dont vous devez vérifier la légalité. Voir <a href="guide-m3u.html">Lire une playlist M3U</a>.</p>

    <h2 id="fonctions">Ce que propose l'application</h2>
    <ul>
      <li>Un accueil dans l'esprit de la version de bureau : grandes tuiles Direct, Films, Séries, YouTube et Mes vidéos, puis Reprendre, Récents, Favoris, Guide TV et Enregistrements.</li>
      <li>Direct en liste, en affichage Cinéma ou par thèmes, avec le replay quand votre fournisseur le propose.</li>
      <li>Guide TV en grille comme sur Mac : une ligne par chaîne, heures et chaînes toujours visibles, pincement pour zoomer l'échelle du temps, filtres par favoris, récents, thème ou catégorie.</li>
      <li>Films et séries en affichage Cinéma ou en grille, avec fiches, saisons et épisodes, et enchaînement automatique des épisodes.</li>
      <li>Lecteur plein écran avec gestes (double appui pour avancer, reculer ou mettre en pause, glisser pour le volume, la luminosité ou changer de chaîne), vitesse de lecture, format d'image, programme en cours et infos du flux. Mini-lecteur, direct en différé et son qui continue écran verrouillé.</li>
      <li>Enregistrement du direct, téléchargements, alertes de programmes.</li>
      <li>Mes vidéos : Jellyfin, Emby, Plex, dossiers et galerie de l'appareil, avec tris, filtres et regroupements. YouTube.</li>
      <li><a href="multivue.html">MultiVue</a> avec plusieurs chaînes en même temps, si vos sources autorisent plusieurs connexions.</li>
    </ul>

    <h2 id="icloud">Synchronisation iCloud</h2>
    <p>En option et désactivée par défaut, la synchronisation iCloud retrouve vos sources, favoris, historique, catégories, réglages d'affichage, reprise de lecture et fiches corrigées sur vos iPhone, iPad et Mac. Elle passe par un dossier de votre iCloud Drive, à choisir identique sur chaque appareil. Les mots de passe sont synchronisés seulement si vous le décidez, et chiffrés par une phrase secrète de votre choix.</p>

    <h2 id="limites">Ce qui diffère du Mac</h2>
    <ul>
      <li>Pas d'image dans l'image pour l'instant.</li>
      <li>Pas d'enregistrement programmé : l'application ne peut pas se réveiller seule sur iPhone. Utilisez les alertes de programmes, ou le Mac.</li>
      <li>AirPlay envoie le son vers une Apple TV ou un HomePod. Pour la vidéo, utilisez la recopie d'écran d'iOS.</li>
    </ul>
    <p>Voir aussi <a href="apple-tv.html">Kastideo pour Apple TV</a>.</p>
""",
        "en": """    <h1>Kastideo for iPhone and iPad</h1>
    <p class="page-lead">A native app for iOS 17 or later. It is being tested through TestFlight, Apple's service for trying an app before its release. We hope to see it on the App Store soon, with no date announced for now.</p>
    <div class="callout"><b class="label">Not on the App Store yet</b><p>For now, the only way to try Kastideo on iPhone and iPad is TestFlight. There is no file to install by hand.</p></div>

    <h2 id="participer">Join the test</h2>
    <ol>
      <li>Write to <code>contact@kastideo.com</code> with the email address of your Apple ID and your device (iPhone or iPad). You receive a TestFlight invitation.</li>
      <li>Install the free <b>TestFlight</b> app from the App Store.</li>
      <li>Open the invitation, then install <b>Kastideo</b> from TestFlight.</li>
    </ol>
    <p>Updates also arrive through TestFlight. Your feedback is valuable: the playback log can be shared from Settings &gt; About.</p>
    <p>No source yet? The <b>Try the demo</b> button loads a royalty-free playlist so you can discover the app.</p>

    <h2 id="demarrer">First launch</h2>
    <p>Read and accept the notice, then tap <b>Add a source</b> (Xtream Codes or M3U list). You can also import your configuration from a Mac, a PC or an Android device: sources, favourites and categories. Kastideo provides no channels: content comes from your sources, whose legality you must check. See <a href="guide-m3u.html">Play an M3U playlist</a>.</p>

    <h2 id="fonctions">What the app offers</h2>
    <ul>
      <li>A home screen in the spirit of the desktop version: large Live, Movies, Series, YouTube and My videos tiles, then Continue, Recents, Favourites, TV guide and Recordings.</li>
      <li>Live TV as a list, in Cinema display or by themes, with replay when your provider offers it.</li>
      <li>Grid TV guide like on Mac: one row per channel, hours and channels always visible, pinch to zoom the time scale, filters by favourites, recents, theme or category.</li>
      <li>Movies and series in Cinema display or as a grid, with details pages, seasons and episodes, and automatic playback of the next episode.</li>
      <li>Full-screen player with gestures (double-tap to skip forward, back or pause, drag for volume, brightness or to change channel), playback speed, picture format, current programme and stream info. Mini player, time-shifted live and sound that keeps playing with the screen locked.</li>
      <li>Live recording, downloads, programme alerts.</li>
      <li>My videos: Jellyfin, Emby, Plex, folders and the device gallery, with sorting, filters and grouping. YouTube.</li>
      <li><a href="multivue.html">MultiView</a> with several channels at once, if your sources allow several connections.</li>
    </ul>

    <h2 id="icloud">iCloud sync</h2>
    <p>Optional and off by default, iCloud sync brings your sources, favourites, history, categories, display settings, resume positions and corrected pages to your iPhone, iPad and Mac. It goes through a folder of your iCloud Drive, which you choose to be the same on every device. Passwords are synchronised only if you decide so, and encrypted with a passphrase of your choice.</p>

    <h2 id="limites">What differs from the Mac</h2>
    <ul>
      <li>No picture in picture for now.</li>
      <li>No scheduled recording: the app cannot wake itself on iPhone. Use programme alerts, or the Mac.</li>
      <li>AirPlay sends sound to an Apple TV or a HomePod. For video, use iOS screen mirroring.</li>
    </ul>
    <p>See also <a href="apple-tv.html">Kastideo for Apple TV</a>.</p>
""",
    },
    # ---------------------------------------------------------------- APPLE TV
    {
        "slug": "apple-tv",
        "title_fr": "Kastideo pour Apple TV",
        "title_en": "Kastideo for Apple TV",
        "blurb_fr": "En test via TestFlight, bientôt sur l'App Store nous l'espérons.",
        "blurb_en": "Being tested through TestFlight, hopefully soon on the App Store.",
        "tag": "preview",
        "desc": "Kastideo pour Apple TV : en test via TestFlight, comment participer, et en attendant, comment regarder Kastideo sur une Apple TV.",
        "fr": """    <h1>Kastideo pour Apple TV</h1>
    <p class="page-lead">Une version pour Apple TV est en préparation. Elle est en test via TestFlight, le service d'Apple pour essayer une application avant sa publication. Nous espérons la voir bientôt sur l'App Store, sans date annoncée pour l'instant.</p>
    <div class="callout"><b class="label">Pas encore sur l'App Store</b><p>Pour l'instant, le seul moyen d'essayer Kastideo sur Apple TV est TestFlight. Cette version est un test : elle peut changer et ses fonctions ne sont pas toutes décrites ici.</p></div>

    <h2 id="participer">Participer au test</h2>
    <ol>
      <li>Écrivez à <code>contact@kastideo.com</code> en indiquant l'adresse e-mail de votre identifiant Apple et le modèle de votre Apple TV. Vous recevez une invitation TestFlight.</li>
      <li>Sur l'Apple TV, installez l'application gratuite <b>TestFlight</b> depuis l'App Store.</li>
      <li>Ouvrez l'invitation, puis installez <b>Kastideo</b> depuis TestFlight.</li>
    </ol>
    <p>Les mises à jour arrivent aussi par TestFlight. Vos retours sont précieux.</p>
    <p>Pas encore de source ? Le bouton <b>Essayer la démo</b> charge une playlist libre de droits pour découvrir l'application.</p>
    <p>Vous pouvez aussi envoyer votre configuration depuis l'iPhone vers l'Apple TV par le réseau local, sans saisir d'adresse à la télécommande.</p>

    <h2 id="attendant">En attendant</h2>
    <ul>
      <li>Sur iPhone et iPad, Kastideo est aussi en test : voir <a href="ios.html">Kastideo pour iPhone et iPad</a>.</li>
      <li>Depuis un Mac, vous pouvez envoyer l'image vers une Apple TV par la recopie d'écran de macOS : voir <a href="cast.html">Envoyer à la télévision</a>.</li>
    </ul>
    <p>Kastideo ne fournit aucune chaîne : le contenu vient de vos sources, dont vous devez vérifier la légalité.</p>
""",
        "en": """    <h1>Kastideo for Apple TV</h1>
    <p class="page-lead">A version for Apple TV is in the works. It is being tested through TestFlight, Apple's service for trying an app before its release. We hope to see it on the App Store soon, with no date announced for now.</p>
    <div class="callout"><b class="label">Not on the App Store yet</b><p>For now, the only way to try Kastideo on Apple TV is TestFlight. This version is a test: it may change and not all its features are described here.</p></div>

    <h2 id="participer">Join the test</h2>
    <ol>
      <li>Write to <code>contact@kastideo.com</code> with the email address of your Apple ID and your Apple TV model. You receive a TestFlight invitation.</li>
      <li>On the Apple TV, install the free <b>TestFlight</b> app from the App Store.</li>
      <li>Open the invitation, then install <b>Kastideo</b> from TestFlight.</li>
    </ol>
    <p>Updates also arrive through TestFlight. Your feedback is valuable.</p>
    <p>No source yet? The <b>Try the demo</b> button loads a royalty-free playlist so you can discover the app.</p>
    <p>You can also send your configuration from the iPhone to the Apple TV over the local network, without typing an address with the remote.</p>

    <h2 id="attendant">In the meantime</h2>
    <ul>
      <li>On iPhone and iPad, Kastideo is also being tested: see <a href="ios.html">Kastideo for iPhone and iPad</a>.</li>
      <li>From a Mac, you can send the picture to an Apple TV with macOS screen mirroring: see <a href="cast.html">Casting to a TV</a>.</li>
    </ul>
    <p>Kastideo provides no channels: content comes from your sources, whose legality you must check.</p>
""",
    },
]

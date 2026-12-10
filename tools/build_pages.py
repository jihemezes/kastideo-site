#!/usr/bin/env python3
"""Génère le site statique (FR à la racine, EN sous /en/) dans public/.

Usage : python3 tools/build_pages.py   (depuis la racine du dépôt)

Sources :
  - tools/src/index.body.html : corps de l'accueil, bilingue (attributs data-fr / data-en) ;
  - tools/pages_*.py : textes FR et EN des autres pages ;
  - tools/seo.py : titres et descriptions de référencement.
Chaque langue a ses propres pages (adresses séparées, balises hreflang). Cloudflare sert
les pages sans « .html » : les adresses canoniques sont donc /direct et /en/direct.
Ne modifiez pas à la main les .html générés : relancez ce script.
"""
import html as htmllib
import json
import os
import re
from html.parser import HTMLParser
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from pages_features import FEATURES  # noqa: E402
from pages_versions import VERSIONS  # noqa: E402
from pages_other import OTHER, kofi_button  # noqa: E402
from pages_seo import COMPARE  # noqa: E402
from pages_guides import GUIDES, NEWS  # noqa: E402
from seo import META  # noqa: E402
import pages_legal as L  # noqa: E402
import illustrations  # noqa: E402

PUB = os.path.join(ROOT, "public")
SITE = "https://kastideo.com"
LASTMOD = "2026-12-10"
LANGS = ("fr", "en")

LEGAL = [
    {"slug": "confidentialite", "title_fr": "Politique de confidentialité", "title_en": "Privacy policy",
     "fr": L.PRIV_FR, "en": L.PRIV_EN},
    {"slug": "mentions-legales", "title_fr": "Mentions légales", "title_en": "Legal notice",
     "fr": L.LEGAL_FR, "en": L.LEGAL_EN},
]

ARIA_EN = {
    "Remonter en haut de la page": "Back to top of the page",
    "Fil d'Ariane": "Breadcrumb",
    "Navigation principale": "Main navigation",
    "Plan du site": "Site map",
    "Icône de Kastideo": "Kastideo icon",
    "Quel fichier télécharger": "Which file to download",
    "Accès principaux": "Main access",
    "Logo TMDB": "TMDB logo",
    "Changer de langue": "Change language",
    "Comparaison": "Comparison",
    "Menu": "Menu",
    "Ouvrir le menu": "Open the menu",
    "Afficher les guides": "Show the guides",
    "Guides": "Guides",
    "Menu mobile": "Mobile menu",
    "Rechercher dans l'aperçu": "Search in the preview",
}


def _guides_index(lang):
    fr = lang == "fr"
    h2 = {"install": ("Installer Kastideo", "Install Kastideo"), "setup": ("Ajouter vos sources et configurer", "Add your sources and set up"),
          "use": ("Utiliser Kastideo au quotidien", "Use Kastideo day to day")}
    lead = ("Des guides pas à pas, un sujet par page. Choisissez votre besoin : installer l'application, ajouter vos sources, ou profiter du guide TV, du replay et des enregistrements.",
            "Step-by-step guides, one topic per page. Pick what you need: install the app, add your sources, or make the most of the TV guide, replay and recording.")
    out = [f"    <h1>{'Guides' if fr else 'Guides'}</h1>", f'    <p class="page-lead">{lead[0] if fr else lead[1]}</p>']
    for cat in ("install", "setup", "use"):
        out.append(f'\n    <h2 id="{cat}">{h2[cat][0] if fr else h2[cat][1]}</h2>\n    <div class="cards">')
        items = [g for g in GUIDES if g.get("cat") == cat]
        for g in items:
            out.append(f'      <a class="card link" href="{g["slug"]}.html"><h3>{g["title_fr"] if fr else g["title_en"]}</h3><p>{g["blurb_fr"] if fr else g["blurb_en"]}</p></a>')
        if cat == "install":
            out.append('      <a class="card link" href="ios.html"><h3>' + ("iPhone et iPad (test)" if fr else "iPhone and iPad (testing)") + '</h3><p>'
                       + ("Participer au test sur TestFlight." if fr else "Join the TestFlight test.") + '</p></a>')
            out.append('      <a class="card link" href="apple-tv.html"><h3>Apple TV</h3><p>'
                       + ("Version en test sur TestFlight." if fr else "Version being tested on TestFlight.") + '</p></a>')
        out.append("    </div>")
    out.append('\n    <p class="note">' + ("Une question qui n'est pas traitée ? Consultez la <a href=\"faq.html\">FAQ</a> ou écrivez à <code>contact@kastideo.com</code>."
               if fr else "A question not covered? See the <a href=\"faq.html\">FAQ</a> or write to <code>contact@kastideo.com</code>.") + "</p>\n")
    return "\n".join(out)


OTHER.append({"slug": "guides", "title_fr": "Guides", "title_en": "Guides",
              "desc": "Guides pas à pas pour Kastideo : installation, sources, guide TV, replay, enregistrement, iCloud, fiches films.",
              "fr": _guides_index("fr"), "en": _guides_index("en")})


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def bi(fr, en, tag="span", extra=""):
    """Élément bilingue source (data-fr / data-en), résolu par localize()."""
    return f'<{tag}{extra} data-fr="{esc(fr)}" data-en="{esc(en)}">{fr}</{tag}>'


# --------------------------------------------------------------------------- adresses
def url_path(slug, lang):
    """Adresse canonique sans domaine."""
    if slug == "index":
        return "/" if lang == "fr" else "/en/"
    return f"/{slug}" if lang == "fr" else f"/en/{slug}"


def url_abs(slug, lang):
    return SITE + url_path(slug, lang)


# --------------------------------------------------------------------------- langue
BI = re.compile(
    r'<(?P<tag>[a-z0-9]+)(?P<a>[^<>]*?)\sdata-fr="(?P<fr>[^"]*)"\sdata-en="(?P<en>[^"]*)"(?P<b>[^<>]*)>(?P<inner>.*?)</(?P=tag)>',
    re.S,
)
HREF = re.compile(r'(?P<attr>href|src)="(?P<v>[^"]*)"')


def _fix_link(attr, v, lang):
    if re.match(r"^(https?:|mailto:|#|/|data:)", v):
        return v
    m = re.match(r"^([a-z0-9-]+)\.html(#.*)?$", v)
    if m:
        slug, frag = m.group(1), m.group(2) or ""
        return url_path(slug, lang) + frag
    if re.search(r"\.(css|js|png|webp|jpg|svg|woff2|xml|txt)$", v):
        return "/" + v
    return v


def localize(doc, lang):
    """Résout les éléments bilingues, les libellés ARIA et les adresses pour une langue."""
    def rep(m):
        txt = htmllib.unescape(m.group(lang))
        return f'<{m.group("tag")}{m.group("a")}{m.group("b")}>{txt}</{m.group("tag")}>'
    doc = BI.sub(rep, doc)
    if lang == "en":
        def aria(m):
            return f'{m.group(1)}="{ARIA_EN.get(htmllib.unescape(m.group(2)), m.group(2))}"'
        doc = re.sub(r'(aria-label|alt)="([^"]*)"', aria, doc)
    doc = HREF.sub(lambda m: f'{m.group("attr")}="{_fix_link(m.group("attr"), m.group("v"), lang)}"', doc)
    return doc


# --------------------------------------------------------------------------- JSON-LD
def jsonld(slug, lang, title, desc, crumbs_list):
    url = url_abs(slug, lang)
    data = []
    if slug == "index":
        data.append({"@type": "WebSite", "@id": SITE + "/#site", "url": url_abs("index", lang), "name": "Kastideo",
                     "inLanguage": lang})
        data.append({
            "@type": "SoftwareApplication", "name": "Kastideo",
            "applicationCategory": "MultimediaApplication",
            "operatingSystem": "macOS, Windows, Linux, Android",
            "description": desc, "url": url, "image": SITE + "/icon-512.png",
            "inLanguage": lang,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "downloadUrl": url_abs("telecharger", lang),
        })
    else:
        data.append({"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc,
                     "inLanguage": lang, "isPartOf": {"@id": SITE + "/#site"}})
        if crumbs_list:
            items = []
            for i, (name, path) in enumerate(crumbs_list, 1):
                it = {"@type": "ListItem", "position": i, "name": name}
                if path:
                    it["item"] = SITE + path
                items.append(it)
            data.append({"@type": "BreadcrumbList", "itemListElement": items})
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": data},
                                                                 ensure_ascii=False, separators=(",", ":")) + "</script>\n"


# --------------------------------------------------------------------------- éléments communs
def head(slug, lang):
    t, d = META[slug][lang]
    full = t if slug == "index" else f"{t} | Kastideo"
    other = "en" if lang == "fr" else "fr"
    img = f"{SITE}/og-{lang}.jpg"
    alt = ("Kastideo, lecteur IPTV pour Mac, Windows, Linux, Android, iPhone, iPad et Apple TV" if lang == "fr"
           else "Kastideo, IPTV player for Mac, Windows, Linux, Android, iPhone, iPad and Apple TV")
    loc, loc2 = ("fr_FR", "en_US") if lang == "fr" else ("en_US", "fr_FR")
    return t, d, f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(full)}</title>
<meta name="description" content="{esc(d)}">
<meta name="theme-color" content="#0F0524">
<link rel="canonical" href="{url_abs(slug, lang)}">
<link rel="alternate" hreflang="fr" href="{url_abs(slug, 'fr')}">
<link rel="alternate" hreflang="en" href="{url_abs(slug, 'en')}">
<link rel="alternate" hreflang="x-default" href="{url_abs(slug, 'fr')}">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/icon-192.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Kastideo">
<meta property="og:locale" content="{loc}">
<meta property="og:locale:alternate" content="{loc2}">
<meta property="og:url" content="{url_abs(slug, lang)}">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(d)}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(full)}">
<meta name="twitter:description" content="{esc(d)}">
<meta name="twitter:image" content="{img}">
<link rel="preload" href="/fonts/nunito-latin-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css">
</head>
"""


GLOBE = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/>'
         '<path d="M3 12h18M12 3c2.6 2.7 3.9 5.7 3.9 9s-1.3 6.3-3.9 9c-2.6-2.7-3.9-5.7-3.9-9S9.4 5.7 12 3z" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>')


def lang_link(slug, lang, ident=True):
    i = ' id="lang"' if ident else ""
    if lang == "fr":
        return f'<a class="lang"{i} href="{url_path(slug, "en")}" hreflang="en" lang="en" aria-label="Changer de langue : English">{GLOBE}<span>EN</span></a>'
    return f'<a class="lang"{i} href="{url_path(slug, "fr")}" hreflang="fr" lang="fr" aria-label="Change language: Français">{GLOBE}<span>FR</span></a>'


# --------------------------------------------------------------------------- bandeau
CAT_TITLES = {"install": ("Installer", "Install"), "setup": ("Configurer", "Set up"), "use": ("Utiliser", "Use")}
MENU_NAMES = {
    "guide-android-tv": ("Android TV", "Android TV"),
    "guide-fire-tv": ("Fire TV", "Fire TV"),
    "guide-raspberry-pi": ("Raspberry Pi", "Raspberry Pi"),
    "guide-m3u": ("Playlist M3U", "M3U playlist"),
    "guide-xtream-codes": ("Xtream Codes", "Xtream Codes"),
    "guide-icloud": ("Synchro iCloud", "iCloud sync"),
    "guide-films-series": ("Fiches films et séries (TMDB)", "Film and series details (TMDB)"),
    "guide-epg-replay": ("Guide TV et replay", "TV guide and replay"),
    "guide-enregistrer": ("Enregistrer une émission", "Record a programme"),
    "guide-chaines-du-monde": ("Chaînes du monde", "World channels"),
    "guide-ipv4": ("Erreur 520 : forcer l'IPv4", "Error 520: force IPv4"),
    "guide-listes-m3u-publiques": ("Listes M3U publiques", "Public M3U lists"),
}
EXTRA_INSTALL = [("ios", "iPhone et iPad (test)", "iPhone and iPad (testing)"), ("apple-tv", "Apple TV (test)", "Apple TV (testing)")]

SEARCH_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/>'
              '<path d="M16 16l4.5 4.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>')
CHEVRON = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BURGER = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 7h16M4 12h16M4 17h16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'


def guide_groups():
    """[(catégorie, [(slug, nom FR, nom EN)])] pour le menu Guides."""
    out = []
    for cat in ("install", "setup", "use"):
        items = [(g["slug"],) + MENU_NAMES[g["slug"]] for g in GUIDES if g.get("cat") == cat]
        if cat == "install":
            items += EXTRA_INSTALL
        out.append((cat, items))
    return out


def _guide_cols(mobile=False):
    cols = []
    for cat, items in guide_groups():
        t_fr, t_en = CAT_TITLES[cat]
        li = "".join(f'<li>{bi(fr, en, "a", " href=" + chr(34) + slug + ".html" + chr(34))}</li>' for slug, fr, en in items)
        cols.append(f'<div class="dd-col">{bi(t_fr, t_en, "p", " class=" + chr(34) + "dd-title" + chr(34))}<ul>{li}</ul></div>')
    return "".join(cols)


def top_header(slug_for_lang):
    """Bandeau commun à toutes les pages (verre dépoli, une seule ligne)."""
    all_link = bi("Tous les guides", "All guides", "a", ' class="dd-all" href="guides.html"')
    mobile_links = "".join(
        f'<li>{bi(fr, en, "a", " href=" + chr(34) + href + chr(34))}</li>'
        for href, fr, en in (("index.html#fonctions", "Fonctions", "Features"), ("index.html#versions", "Versions", "Versions"),
                             ("nouveautes.html", "Nouveautés", "What's new"), ("faq.html", "FAQ", "FAQ"))
    )
    return f"""<header class="top" id="haut">
  <div class="top-in">
    <a class="brand" href="index.html">
      <img src="icon-112.png" alt="Icône de Kastideo" width="40" height="40">
      <div>
        <strong>Kastideo</strong>
        {bi("Lecteur IPTV et médias", "IPTV and media player", "span", ' class="tagline"')}
      </div>
    </a>
    <nav class="main" aria-label="Navigation principale">
      {bi("Fonctions", "Features", "a", ' href="index.html#fonctions"')}
      {bi("Versions", "Versions", "a", ' href="index.html#versions"')}
      <div class="dd">
        {bi("Guides", "Guides", "a", ' class="dd-link" href="guides.html"')}<button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-menu" aria-label="Afficher les guides">{CHEVRON}</button>
        <div class="dd-menu" id="dd-menu">
          <div class="dd-cols">{_guide_cols()}</div>
          {all_link}
        </div>
      </div>
      {bi("Nouveautés", "What's new", "a", ' href="nouveautes.html"')}
      {bi("FAQ", "FAQ", "a", ' href="faq.html"')}
    </nav>
    <div class="top-actions">
      <button class="search-btn" id="search-open" type="button" hidden aria-label="Rechercher / Search">{SEARCH_SVG}</button>
      {kofi_button("Offrir un café", False, "Buy me a coffee")}
      @@LANG@@
      {bi("Télécharger", "Download", "a", ' class="btn primary small dl-top" href="telecharger.html"')}
      <button class="burger" type="button" aria-expanded="false" aria-controls="m-panel" aria-label="Ouvrir le menu">{BURGER}</button>
    </div>
  </div>
  <div class="m-panel" id="m-panel" hidden>
    <ul class="m-links">{mobile_links}</ul>
    <details class="m-guides">
      <summary>{bi("Guides", "Guides", "span")}</summary>
      <div class="dd-cols">{_guide_cols()}</div>
      {all_link}
    </details>
    <div class="m-foot">
      {bi("Télécharger", "Download", "a", ' class="btn primary small" href="telecharger.html"')}
      {kofi_button("Offrir un café", False, "Buy me a coffee")}
      @@LANG2@@
    </div>
  </div>
</header>
"""


def header(slug):
    return f"""<body>
<a class="skip" href="#contenu" data-fr="Aller au contenu" data-en="Skip to content">Aller au contenu</a>
<div class="backdrop" aria-hidden="true">
  <img src="backdrop.webp" alt="" width="256" height="256">
</div>

{top_header(slug)}
<div class="wrap">
"""


def with_lang(html, slug, lang):
    return html.replace("@@LANG@@", lang_link(slug, lang)).replace("@@LANG2@@", lang_link(slug, lang, False))


def crumb_data(group, p):
    """Liste (nom FR, nom EN, chemin) du fil d'Ariane."""
    items = [("Accueil", "Home", "index")]
    if group == "features":
        items.append(("Fonctions", "Features", "index#fonctions"))
    elif group == "versions":
        items.append(("Versions", "Versions", "index#versions"))
    elif group == "guides":
        items.append(("Guides", "Guides", "guides"))
    items.append((p["title_fr"], p["title_en"], None))
    return items


def crumbs_html(items):
    parts = []
    for fr, en, target in items:
        if target:
            slug, _, frag = target.partition("#")
            href = "index.html" + ("#" + frag if frag else "") if slug == "index" else slug + ".html"
            parts.append(bi(fr, en, "a", f' href="{href}"'))
        else:
            parts.append(bi(fr, en, "span", ' aria-current="page"'))
    return '  <nav class="crumbs" aria-label="Fil d\'Ariane">' + ' <span aria-hidden="true">›</span> '.join(parts) + "</nav>\n"


def related(pages, me):
    i = [p["slug"] for p in pages].index(me)
    pick = [pages[(i + k) % len(pages)] for k in (1, 2, 3)]
    pick = [p for p in pick if p["slug"] != me][:3]
    cards = []
    for p in pick:
        cards.append(
            f'      <a class="card link" href="{p["slug"]}.html">\n'
            f'        {bi(p["title_fr"], p["title_en"], "h3")}\n'
            f'        {bi(p["blurb_fr"], p["blurb_en"], "p")}\n'
            f'      </a>'
        )
    return (
        '  <section class="related" aria-labelledby="t-related">\n'
        f'    {bi("Voir aussi", "See also", "h2", " id=" + chr(34) + "t-related" + chr(34) + " class=" + chr(34) + "sec" + chr(34))}\n'
        '    <div class="cards">\n' + "\n".join(cards) + "\n    </div>\n  </section>\n"
    )


def cta():
    return (
        '  <aside class="cta-band" aria-label="Télécharger">\n'
        f'    <div>{bi("Prêt à essayer ?", "Ready to try?", "strong")}'
        f'{bi("Kastideo est gratuit et sans compte.", "Kastideo is free and needs no account.", "span")}</div>\n'
        f'    <div class="actions">{bi("Télécharger Kastideo", "Download Kastideo", "a", " class=" + chr(34) + "btn primary" + chr(34) + " href=" + chr(34) + "telecharger.html" + chr(34))}'
        f'{bi("Soutenir le projet", "Support the project", "a", " class=" + chr(34) + "btn ghost" + chr(34) + " href=" + chr(34) + "soutenir.html" + chr(34))}</div>\n'
        "  </aside>\n"
    )


def sitemap_block():
    def col(title_fr, title_en, items):
        li = "\n".join(
            f'        <li><a href="{p["slug"]}.html" data-fr="{esc(p["title_fr"])}" data-en="{esc(p["title_en"])}">{p["title_fr"]}</a></li>'
            for p in items
        )
        return (
            f'      <div><p class="small-title" data-fr="{esc(title_fr)}" data-en="{esc(title_en)}">{title_fr}</p>\n'
            f"      <ul>\n{li}\n      </ul></div>"
        )
    return (
        '<nav class="sitemap" aria-label="Plan du site">\n'
        + col("Fonctions", "Features", FEATURES) + "\n"
        + col("Versions", "Versions", VERSIONS + [OTHER[0]]) + "\n"
        + col("Guides", "Guides", GUIDES) + "\n"
        + col("Comparer", "Compare", COMPARE) + "\n"
        + col("Projet", "Project", [NEWS, OTHER[1]] + LEGAL) + "\n"
        "    </nav>"
    )


TO_TOP = (
    '  <a class="to-top" href="#haut" aria-label="Remonter en haut de la page" hidden>'
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>\n'
)


# Captures réelles de l'application (démo : playlist publique), interface en français.
SHOTS = {
    "index": ("app-home", 1600, 956,
              "Accueil de Kastideo : Direct, Films, Séries, Mes vidéos, Guide TV, YouTube et Enregistrements",
              "Kastideo home screen: Live, Movies, Series, My videos, TV guide, YouTube and Recordings",
              "L'accueil de Kastideo.", "The Kastideo home screen."),
    "direct": ("app-direct", 1600, 1017,
               "Interface Classique de Kastideo : liste des chaînes, lecteur et catégories",
               "Kastideo Classic interface: channel list, player and categories",
               "L'interface Classique : catégories, chaînes et lecteur.", "The Classic interface: categories, channels and player."),
    "guide-tv": ("app-guide-tv", 1600, 957,
                 "Guide TV de Kastideo en grille sur 6 heures",
                 "Kastideo grid TV guide over 6 hours",
                 "Le guide TV en grille, ici sur 6 heures.", "The grid TV guide, here over 6 hours."),
    "interfaces": ("app-interfaces", 900, 848,
                   "Réglages d'apparence : couleur d'accent et choix de l'interface Classique, Cinéma ou TV",
                   "Appearance settings: accent colour and choice of Classic, Cinema or TV interface",
                   "Réglages > Apparence : une interface par type de contenu.", "Settings > Appearance: one interface per content type."),
    "films-series": ("app-films", 1600, 1028,
                     "Mes vidéos dans Kastideo : grille d'affiches de films avec filtres par genre et par année",
                     "My videos in Kastideo: grid of movie posters with genre and year filters",
                     "Mes vidéos : affiches, filtres et fiches corrigées, ici avec des courts-métrages libres de la fondation Blender.",
                     "My videos: posters, filters and corrected pages, here with free short films from the Blender Foundation."),
    "multivue": ("app-multivue-grid", 1600, 1031,
                 "MultiVue de Kastideo : quatre chaînes en grille, dont deux issues de sources différentes",
                 "Kastideo MultiView: four channels in a grid, from different sources",
                 "La MultiVue en grille : quatre chaînes, la source de chacune est indiquée sur sa vignette.",
                 "MultiView in a grid: four channels, each tile shows its source."),
    "multivue-pip": ("app-multivue-pip", 1600, 1024,
                     "MultiVue de Kastideo en mode une grande image avec une vignette flottante dans un coin",
                     "Kastideo MultiView in one-big-picture mode with a floating thumbnail in a corner",
                     "Une grande image et une vignette flottante, que l'on déplace et que l'on échange d'un double-clic.",
                     "One big picture and a floating thumbnail, which you drag and swap with a double-click."),
    "films-fiche": ("app-fiche", 1600, 954,
                    "Fiche d'un film dans Kastideo : affiche, année, durée, genres, note, résumé et lien Corriger la fiche",
                    "Movie page in Kastideo: poster, year, runtime, genres, rating, plot and a Fix the page link",
                    "Une fiche complète, avec le lien Corriger la fiche en bas.",
                    "A complete page, with the Fix the page link at the bottom."),
    "guide-m3u": ("app-welcome", 1400, 834,
                      "Écran de bienvenue de Kastideo avec le bouton Ajouter une source",
                      "Kastideo welcome screen with the Add a source button",
                      "Au premier lancement : Ajouter une source.", "At first launch: Add a source."),
}


def real_figure(slug, lang, lazy=True):
    if slug not in SHOTS:
        return None
    f, w, h, afr, aen, cfr, cen = SHOTS[slug]
    alt, cap = (afr, cfr) if lang == "fr" else (aen, cen)
    if lang == "en":
        cap += " Screenshot of the French interface."
    return (f'<figure class="app-shot"><img src="/img/{f}.webp" width="{w}" height="{h}" alt="{esc(alt)}"'
            f'{" loading=" + chr(34) + "lazy" + chr(34) + " decoding=" + chr(34) + "async" + chr(34) if lazy else ""}>'
            f'<figcaption>{cap}</figcaption></figure>')


def with_figure(p, lang):
    html = p[lang]
    html = re.sub(r"<!--shot:([\w-]+)-->", lambda m: real_figure(m.group(1), lang), html)
    fig = real_figure(p["slug"], lang) or illustrations.svg(p["slug"], lang)
    if not fig:
        return html
    m = re.search(r'<p class="page-lead">.*?</p>\n', html, flags=re.S)
    return html[:m.end()] + "    " + fig + "\n" + html[m.end():]


def index_source():
    src = open(os.path.join(ROOT, "tools", "src", "index.body.html"), encoding="utf-8").read()
    return re.sub(r"<!--sitemap-->.*?<!--/sitemap-->", lambda m: sitemap_block(), src, flags=re.S)


def footer_of(idx):
    m = re.search(r"  <footer>.*?</footer>", idx, flags=re.S)
    if not m:
        raise SystemExit("index.body.html : pied de page introuvable")
    return m.group(0) + "\n"


def subpage(p, group, siblings, footer, lang):
    slug = p["slug"]
    title, desc, h = head(slug, lang)
    items = crumb_data(group, p)
    crumbs_ld = []
    for fr, en, target in items:
        name = fr if lang == "fr" else en
        if target:
            s, _, frag = target.partition("#")
            crumbs_ld.append((name, url_path(s, lang) + ("#" + frag if frag else "")))
        else:
            crumbs_ld.append((name, None))
    out = h + with_lang(header(slug), slug, lang)
    out += crumbs_html(items)
    out += f'\n  <main class="doc" id="contenu">\n{with_figure(p, lang)}  </main>\n\n'
    out += f'  <p class="back-row">{bi("Retour où vous étiez", "Back to where you were", "a", " class=" + chr(34) + "back-prev" + chr(34) + " href=" + chr(34) + "index.html" + chr(34) + " hidden")}</p>\n\n'
    if siblings:
        out += related(siblings, slug)
    if group in ("features", "versions", "compare", "guides"):
        out += cta()
    out += footer + TO_TOP + "</div>\n"
    out += jsonld(slug, lang, title, desc, crumbs_ld)
    out += '<script src="site.js"></script>\n</body>\n</html>\n'
    return localize(out, lang)


def index_page(idx, lang):
    title, desc, h = head("index", lang)
    body = with_lang(idx.replace("<!--@@HEADER@@-->", top_header("index")), "index", lang)
    body = body.replace("<!--shot:index-->", real_figure("index", lang))
    from highlight import sticker_html, line_html
    body = body.replace("<!--@@STICKER@@-->", sticker_html()).replace("<!--@@HIGHLIGHT_LINE@@-->", line_html())
    back = f'  <p class="back-row">{bi("Retour où vous étiez", "Back to where you were", "a", " class=" + chr(34) + "back-prev" + chr(34) + " href=" + chr(34) + "index.html" + chr(34) + " hidden")}</p>\n'
    body = body.replace("</main>\n", "</main>\n" + back, 1)
    body = re.sub(r'<script src="site.js"></script>\n?', "", body)
    out = h + "<body>\n<a class=\"skip\" href=\"#contenu\" data-fr=\"Aller au contenu\" data-en=\"Skip to content\">Aller au contenu</a>\n" + body
    out += jsonld("index", lang, title, desc, None)
    out += '<script src="site.js"></script>\n</body>\n</html>\n'
    return localize(out, lang)


def _asset_hash(name):
    import hashlib
    return hashlib.md5(open(os.path.join(ROOT, "public", name), "rb").read()).hexdigest()[:8]


# Boutons de téléchargement : tous passent par le Worker (src/worker.js), qui redirige vers le fichier de la
# dernière version existante. Le lien fonctionne donc sans JavaScript et même si l'API GitHub est limitée.
DL_URLS = {
    "mac": "/dl/mac", "win-setup": "/dl/windows", "win-zip": "/dl/windows-zip",
    "deb22": "/dl/deb22", "deb24": "/dl/deb", "appimage-x86": "/dl/linux", "appimage-arm": "/dl/linux-arm",
    "apk-arm64": "/dl/android-arm64", "apk-v7a": "/dl/android-v7a", "apk-universal": "/dl/android-universal",
}


def _dl_links(text):
    def fix(m):
        tag = m.group(0)
        key = re.search(r'data-dl="([^"]+)"', tag).group(1)
        if key not in DL_URLS:
            raise SystemExit("data-dl inconnu : " + key)
        tag = re.sub(r' href="[^"]*"', ' href="%s"' % DL_URLS[key], tag, count=1)
        return re.sub(r' target="_blank"| rel="noopener"', "", tag)
    return re.sub(r'<a [^>]*data-dl="[^"]+"[^>]*>', fix, text)


def write(path, text):
    # Anti-cache : le navigateur recharge site.css / site.js dès qu'ils changent.
    text = _dl_links(text)
    for name in ("site.css", "site.js"):
        text = re.sub(r'(["/])%s"' % re.escape(name), r'\1%s?v=%s"' % (name, _asset_hash(name)), text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)


# --------------------------------------------------------------------------- recherche
class _SearchParser(HTMLParser):
    """Découpe le contenu de <main> en sections (h1/h2) : titre, ancre, texte."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = False
        self.skip = 0
        self.head = None          # balise de titre en cours (h1, h2)
        self.sections = [{"h": "", "a": "", "x": []}]
        self.title = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.in_main = True
        elif self.in_main and tag in ("script", "style", "svg", "figure"):
            self.skip += 1
        elif self.in_main and tag in ("h1", "h2"):
            self.head = tag
            if tag == "h2":
                self.sections.append({"h": "", "a": a.get("id", ""), "x": []})

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        elif self.in_main and tag in ("script", "style", "svg", "figure") and self.skip:
            self.skip -= 1
        elif tag in ("h1", "h2"):
            self.head = None

    def handle_data(self, data):
        if not self.in_main or self.skip:
            return
        t = " ".join(data.split())
        if not t:
            return
        if self.head == "h1":
            self.title = (self.title + " " + t).strip()
        elif self.head == "h2":
            self.sections[-1]["h"] = (self.sections[-1]["h"] + " " + t).strip()
        else:
            self.sections[-1]["x"].append(t)


def search_entries(slug, lang, html):
    p = _SearchParser()
    p.feed(html)
    title = p.title or slug
    out = []
    for i, sec in enumerate(p.sections):
        text = " ".join(sec["x"]).strip()
        if i > 0 and not sec["h"] and not text:
            continue
        if i == 0 and not text and len(p.sections) > 1:
            continue
        out.append({"u": url_path(slug, lang), "t": title, "h": sec["h"], "a": sec["a"], "x": text[:700]})
    return out


NEWS_L = [NEWS]


def main():
    idx = index_source()
    footer = footer_of(idx)
    pages = []  # (slug)
    search = {lang: [] for lang in LANGS}
    for lang in LANGS:
        base = PUB if lang == "fr" else os.path.join(PUB, "en")
        html = index_page(idx, lang)
        write(os.path.join(base, "index.html"), html)
        search[lang] += search_entries("index", lang, html)
        for plist, group in ((FEATURES, "features"), (VERSIONS, "versions"), (COMPARE, "compare"), (GUIDES, "guides"), (NEWS_L, "news"),
                             (OTHER, "other"), (LEGAL, "legal")):
            for p in plist:
                html = subpage(p, group, plist if group in ("features", "versions", "compare", "guides") else None, footer, lang)
                write(os.path.join(base, p["slug"] + ".html"), html)
                search[lang] += search_entries(p["slug"], lang, html)
    slugs = ["index"] + [p["slug"] for pl in (FEATURES, VERSIONS, COMPARE, GUIDES, NEWS_L, OTHER, LEGAL) for p in pl]

    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for s in slugs:
        for lang in LANGS:
            sm.append("  <url>")
            sm.append(f"    <loc>{url_abs(s, lang)}</loc>")
            sm.append(f"    <lastmod>{LASTMOD}</lastmod>")
            for l2 in LANGS:
                sm.append(f'    <xhtml:link rel="alternate" hreflang="{l2}" href="{url_abs(s, l2)}"/>')
            sm.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url_abs(s, "fr")}"/>')
            sm.append("  </url>")
    sm.append("</urlset>")
    write(os.path.join(PUB, "sitemap.xml"), "\n".join(sm) + "\n")

    write(os.path.join(PUB, "robots.txt"), f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    for lang in LANGS:
        write(os.path.join(PUB, f"search-{lang}.json"), json.dumps(search[lang], ensure_ascii=False, separators=(",", ":")))
    print("Pages générées :", len(slugs) * 2)


if __name__ == "__main__":
    main()

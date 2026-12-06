"""Mise en avant d'une nouveauté sur la page d'accueil : autocollant + pastille.

Pour annoncer une nouvelle version ou fonction, il suffit de modifier HIGHLIGHT
(ou de le mettre à None pour tout retirer), puis de relancer tools/build_pages.py.
Le même mécanisme sert à chaque annonce : rien d'autre à toucher.
"""

HIGHLIGHT = {
    "label": ("Nouveau", "New"),                       # petit mot en haut de l'autocollant
    "title": ("Smartphones Android", "Android phones"),  # texte principal (court)
    "sub": ("Découvrir", "Discover"),                  # texte du bas de l'autocollant
    "line": ("Kastideo a maintenant une interface pour smartphones Android",
             "Kastideo now has an interface for Android smartphones"),  # phrase de la pastille
    "href": "android.html#telephone",
    "icon": "phone",                                   # phone | tv | apple | star
}

ICONS = {  # noqa
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10.5 18.5h3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "tv": '<rect x="3" y="5" width="18" height="12" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M9 20h6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "apple": '<path d="M12 7c-1-2-4-2-5 .5C6 10 7.5 15 9 16.5c1 1 2 .5 3 .5s2 .5 3-.5c1.500-1.5 3-6.5 2-9C16 5 13 5 12 7zM12 6c0-1.5 1-2.5 2.5-3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "star": '<path d="M12 3l2.6 5.600 6 .7-4.500 4.100 1.200 6L12 16.4 6.700 19.4l1.200-6L3.400 9.300l6-.7z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
}


def _a(attr_fr, attr_en):
    return f'data-fr="{attr_fr}" data-en="{attr_en}"'


def sticker_html():
    h = HIGHLIGHT
    if not h:
        return ""
    ico = ICONS[h.get("icon", "star")]
    return (
        f'<a class="sticker" href="{h["href"]}" aria-label="{h["label"][0]} : {h["title"][0]}">'
        f'<svg class="st-ico" width="30" height="30" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ico}</svg>'
        f'<span class="st-label" {_a(*h["label"])}>{h["label"][0]}</span>'
        f'<span class="st-title" {_a(*h["title"])}>{h["title"][0]}</span>'
        f'<span class="st-sub" {_a(*h["sub"])}>{h["sub"][0]} →</span></a>'
    )


def line_html():
    h = HIGHLIGHT
    if not h:
        return ""
    return (
        f'<p class="new-line"><a class="new-pill" href="{h["href"]}" {_a(*h["label"])}>{h["label"][0]}</a> '
        f'<a href="{h["href"]}" {_a(*h["line"])}>{h["line"][0]}</a> <span aria-hidden="true">→</span></p>'
    )

# -*- coding: utf-8 -*-
"""Component catalog: live preview plus HTML, in the Designers Italia pattern."""
from html import escape
from pathlib import Path

SPRITE = """<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">
<symbol id="it-arrow-right" viewBox="0 0 24 24"><path d="M13.9 5.4l-.7.7 5.3 5.4H3v1h15.5l-5.3 5.4.7.7 6.6-6.6-6.6-6.6z"/></symbol>
<symbol id="it-clip" viewBox="0 0 24 24"><path d="M11 22c-1.6.1-2.9-1.2-3-2.8V6c0-2.2 1.8-4 4-4s4 1.8 4 4v10h-1V6c0-1.7-1.3-3-3-3S9 4.3 9 6v13c0 1.1.9 2 2 2s2-.9 2-2V8c0-.6-.4-1-1-1s-1 .4-1 1v8h-1V8c0-1.1.9-2 2-2s2 .9 2 2v11c.1 1.6-1.2 2.9-2.8 3H11z"/></symbol>
<symbol id="it-search" viewBox="0 0 24 24"><path d="M21.9 21.1L16 15.3c1.3-1.5 2-3.4 2-5.3 0-4.4-3.6-8-8-8s-8 3.6-8 8 3.6 8 8 8c1.9 0 3.8-.7 5.3-2l5.8 5.9.8-.8zM10 17c-3.9 0-7-3.1-7-7s3.1-7 7-7 7 3.1 7 7-3.1 7-7 7z"/></symbol>
<symbol id="it-user" viewBox="0 0 24 24"><path d="M12 13c2.2 0 4-1.8 4-4V6c0-2.2-1.8-4-4-4S8 3.8 8 6v3c0 2.2 1.8 4 4 4zM9 6c0-1.7 1.3-3 3-3s3 1.3 3 3v3c0 1.7-1.3 3-3 3s-3-1.3-3-3V6zm11 16h-1c0-3.9-3.1-7-7-7s-7 3.1-7 7H4c0-4.4 3.6-8 8-8s8 3.6 8 8z"/></symbol>
</svg>"""

PREVIEW_CSS = """
html, body { margin: 0; height: auto; background: #fff; }
body { overflow-x: hidden; }
.it-header-slim-wrapper { background: #00402b !important; }
.it-header-slim-wrapper a, .it-header-slim-wrapper .navbar-brand { color: #fff !important; font-weight: 700; }
.it-header-center-wrapper { background: #007a52 !important; }
.it-header-center-wrapper a, .it-header-center-wrapper .it-brand-title { color: #fff !important; }
.it-header-center-wrapper .it-brand-wrapper > a { display: flex; align-items: center; gap: 0.85rem; text-decoration: none; }
.it-header-center-wrapper img { height: 3rem; width: auto; display: block; }
.it-header-center-wrapper .it-brand-title { font-size: 1.05rem; font-weight: 600; line-height: 1.25; }
.it-header-navbar-wrapper { background: #007a52 !important; }
.it-header-navbar-wrapper .nav-link, .it-header-navbar-wrapper .nav-link span { color: #fff !important; }
.btn-primary, .chip.bg-success { background-color: #007a52 !important; border-color: #007a52 !important; }
.novita-card__date, .bando-date { font-family: "Roboto Mono", monospace; font-size: 0.875rem; color: #2f475e; }
.novita-card__title, .evento-card__title, .progetto-card__title, .bando-title {
  font-family: "Titillium Web", sans-serif; font-size: 1.35rem; font-weight: 600; line-height: 1.3; color: #000;
}
.novita-card__text, .evento-card__text, .progetto-card__text, .bando-text {
  font-family: "Titillium Web", sans-serif; color: #2f475e;
}
.novita-card__cta, .progetto-card__cta, .bando-cta {
  font-weight: 600; color: #000; text-decoration: none; display: inline-flex; align-items: center; font-size: 0.875rem;
}
.novita-card__cta .icon, .progetto-card__cta .icon { width: 1rem; height: 1rem; }
.focus-cards-title { font-family: "Titillium Web", sans-serif; font-weight: 600; color: #fff; }
.focus-cards-description { font-family: Lora, serif; color: #fff; }
.card-overlay { position: absolute; left: 0; right: 0; bottom: 0; padding: 0.75rem 1rem; background: rgba(0,0,0,.5); color: #fff; font-weight: 600; }
.t-primary { color: #007a52; }
.it-footer { background: #00402b; color: #fff; }
.it-footer a { color: #fff; }
.footer-heading-title { font-size: 1rem; }
.footer-list { list-style: none; padding: 0; margin: 0; }
.footer-list li { margin: 0.25rem 0; }
"""


def _doc(fragment):
    return (
        "<!DOCTYPE html><html lang='it'><head><meta charset='utf-8'>"
        "<link rel='stylesheet' href='https://cdn.jsdelivr.net/npm/bootstrap-italia@2.5.1/dist/css/bootstrap-italia.min.css'>"
        "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Lora&family=Roboto+Mono&family=Titillium+Web:wght@400;600;700&display=swap'>"
        f"<style>{PREVIEW_CSS}</style></head><body>{SPRITE}{fragment}</body></html>"
    )


import re

_TAG = re.compile(r"(<!--.*?-->)|(<[^>]+>)", re.S)
_ATTR = re.compile(r"([^\s=/>]+)(?:(\s*=\s*)(\"[^\"]*\"|'[^']*'|[^\s>]+))?")


def _paint_tag(tag):
    if tag.startswith("<!--"):
        return f'<span class="tok-c">{escape(tag)}</span>'
    matched = re.match(r"^(</?)([^\s>/]+)([\s\S]*?)(/?>)$", tag)
    if not matched:
        return f'<span class="tok-p">{escape(tag)}</span>'
    open_b, name, rest, close_b = matched.groups()
    painted = []
    cursor = 0
    for attr in _ATTR.finditer(rest):
        if attr.start() > cursor:
            painted.append(escape(rest[cursor:attr.start()]))
        painted.append(f'<span class="tok-a">{escape(attr.group(1))}</span>')
        if attr.group(2) is not None:
            painted.append(escape(attr.group(2)))
            painted.append(f'<span class="tok-s">{escape(attr.group(3))}</span>')
        cursor = attr.end()
    painted.append(escape(rest[cursor:]))
    return (
        f'<span class="tok-p">{escape(open_b)}</span>'
        f'<span class="tok-t">{escape(name)}</span>'
        f'{"".join(painted)}'
        f'<span class="tok-p">{escape(close_b)}</span>'
    )


_VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr", "image", "use",
}
_TOKEN = re.compile(r"(<!--.*?-->)|(<[^>]+>)|([^<]+)", re.S)
_ATTR_DROP = re.compile(
    r"""\s(?:style|srcset|sizes|decoding|fetchpriority|data-cursor-ref)=(?:"[^"]*"|'[^']*')""",
    re.S,
)
_WP_CLASS = re.compile(r"^(?:attachment-|size-|wp-)")


def _tag_name(tag):
    matched = re.match(r"</?\s*([^\s>/]+)", tag)
    return matched.group(1).lower() if matched else ""


def _clean_classes(tag):
    def repl(match):
        names = [name for name in match.group(1).split() if not _WP_CLASS.match(name)]
        return f' class="{" ".join(names)}"' if names else ""

    return re.sub(r'\sclass="([^"]*)"', repl, tag)


def standardize(source):
    """Markup da copiare: niente CSS in linea, niente attributi del tema WordPress."""
    source = re.sub(r"<style\b[^>]*>.*?</style>", "", source, flags=re.S | re.I)
    source = re.sub(r"<!--.*?-->", "", source, flags=re.S)
    source = _ATTR_DROP.sub("", source)
    source = re.sub(r"""\sxlink:href=(?:"[^"]*"|'[^']*')""", "", source)
    parts = []
    depth = 0
    for comment, tag, text in _TOKEN.findall(source):
        if comment or not (tag or (text and text.strip())):
            continue
        if text:
            parts.append("  " * depth + " ".join(text.split()))
            continue
        tag = _clean_classes(" ".join(tag.split()))
        name = _tag_name(tag)
        closing = tag.startswith("</")
        if closing:
            depth = max(0, depth - 1)
        parts.append("  " * depth + tag)
        if not closing and name not in _VOID and not tag.endswith("/>"):
            depth += 1
    return "\n".join(parts)


def _highlight(source):
    rows = []
    for number, line in enumerate(source.strip().split("\n"), start=1):
        parts = []
        cursor = 0
        for found in _TAG.finditer(line):
            if found.start() > cursor:
                parts.append(escape(line[cursor:found.start()]))
            parts.append(_paint_tag(found.group(0)))
            cursor = found.end()
        parts.append(escape(line[cursor:]))
        rows.append(
            f'<span class="row"><span class="ln" aria-hidden="true">{number}</span>'
            f'<span class="src">{"".join(parts)}</span></span>'
        )
    return "\n".join(rows)


def _block(anchor, title, where, fragment, flush=False, src="anteprime"):
    code = _highlight(standardize(fragment))
    flush_attr = ' data-flush="true"' if flush else ""
    return f"""<section class="specimen" id="{anchor}">
  <h2>{title}</h2>
  <p class="where">Dove: {where}</p>
  <div class="anteprima" data-size="full"{flush_attr}>
    <div class="anteprima__tools">
      <h3>Anteprima</h3>
      <div class="viewports" role="group" aria-label="Larghezza dell'anteprima">
        <span>Anteprima:</span>
        <button type="button" data-size="mobile" aria-pressed="false">mobile</button>
        <button type="button" data-size="tablet" aria-pressed="false">tablet</button>
        <button type="button" data-size="full" aria-pressed="true">full</button>
      </div>
    </div>
    <div class="anteprima__stage">
      <div class="anteprima__frame">
        <iframe class="bd-frame" title="Anteprima: {escape(title)}" src="{src}/{anchor}.html"></iframe>
      </div>
    </div>
  </div>
  <div class="codebox">
    <div class="codebox__tools">
      <button type="button" class="code-toggle" aria-expanded="false">Mostra codice</button>
      <span class="code-extra">
        <label><input class="code-wrap" type="checkbox"> Mostra codice a capo</label>
        <button type="button" class="code-copy">Copia</button>
      </span>
    </div>
    <pre class="codebox__pre" hidden><code>{code}</code></pre>
  </div>
</section>
"""


ANTEPRIME = Path(__file__).resolve().parent.parent / "docs" / "kit" / "anteprime"

# Stessi raggruppamenti del design system (navigazione, card, form, interfaccia),
# solo con gli elementi che Prossima pubblica davvero.
GROUPS = [
    ("navigazione", "Navigazione", "Gli elementi con cui ci si sposta nel sito.", [
        ("skiplink", "Skiplink", "Tutte le pagine di Prossima, per saltare al contenuto da tastiera.", False),
        ("header", "Header", "Tutte le pagine di Prossima, sopra il contenuto.", True),
        ("breadcrumb", "Breadcrumb", "Scheda di una novità su Prossima.", False),
        ("footer", "Footer", "Tutte le pagine di Prossima, in chiusura.", True),
    ]),
    ("card", "Card", "Le card usate in home e negli elenchi.", [
        ("novita", "Card novità", "Home di Prossima, sezione Notizie.", False),
        ("argomento", "Card argomento", "Home di Prossima, sezione Argomenti.", False),
        ("focus", "Card focus", "Home di Prossima, sezione Focus.", False),
        ("campagna", "Card campagna", "Home di Prossima, carosello delle campagne.", False),
        ("servizio", "Card servizio", "Elenco dei servizi di Prossima.", False),
        ("progetto", "Card progetto", "Elenco dei progetti di Prossima.", False),
        ("persona", "Card persona", "Pagina della Giunta su Prossima.", False),
        ("teaser", "Card teaser", "Scheda di una novità, nel blocco sull’ufficio.", False),
    ]),
    ("form", "Form", "Ricerca e filtri.", [
        ("hero", "Hero di ricerca", "Home di Prossima, prima sezione.", True),
        ("ricerca-modale", "Modale di ricerca", "Finestra di ricerca delle pagine di Prossima.", False),
        ("filtri", "Accordion", "Elenchi di Prossima, per filtrare i risultati.", False),
        ("pulsanti", "Pulsanti e chip", "Pulsante di ricerca nell’hero e chip sulla card novità.", False),
    ]),
    ("interfaccia", "Interfaccia", "Titoli, azioni e valutazione della pagina.", [
        ("titolo-sezione", "Titolo di sezione", "Home di Prossima, sopra le notizie.", False),
        ("leggi-tutte", "Link di chiusura sezione", "Home di Prossima, in fondo alle notizie.", False),
        ("condividi", "Dropdown", "Scheda di una novità, azione Condividi.", False),
        ("valutazione", "Valutazione della pagina", "In fondo a una scheda di Prossima.", False),
    ]),
]


def _ready(anchor):
    path = ANTEPRIME / f"{anchor}.fragment.html"
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8").strip()


def overview():
    parts = [
        "<h1>Componenti</h1>",
        "<p class=\"lead\">Gli elementi usati su Prossima, divisi come nel design system: "
        "navigazione, card, form e interfaccia.</p>",
        "<p>Per ciascuno ci sono il punto del sito in cui compare, l’anteprima e il codice HTML. "
        "I contenuti sono quelli pubblicati su "
        "<a href=\"https://prossima.regione.umbria.it/\">prossima.regione.umbria.it</a>.</p>",
    ]
    for gid, title, lead, items in GROUPS:
        links = []
        for anchor, label, _where, _flush in items:
            if _ready(anchor):
                links.append(f'<li><a href="{gid}/index.html#{anchor}">{label}</a></li>')
        if not links:
            continue
        parts.append(
            f'<section class="sheet" id="{gid}">'
            f"<h2>{title}</h2>"
            f"<p>{lead}</p>"
            f'<ul class="index">{"".join(links)}</ul>'
            f"</section>"
        )
    return "\n".join(parts)


def body(group_id, src="anteprime"):
    group = next(item for item in GROUPS if item[0] == group_id)
    _gid, title, lead, items = group
    blocks = []
    toc_links = []
    for anchor, label, where, flush in items:
        fragment = _ready(anchor)
        if not fragment:
            continue
        toc_links.append(f'<a href="#{anchor}">{label}</a>')
        blocks.append(_block(anchor, label, where, fragment, flush, src))
    toc = "\n".join(toc_links)
    return (
        f"<h1>{title}</h1>"
        f"<p class=\"lead\">{lead}</p>"
        f'<nav class="toc" aria-label="{escape(title)}">{toc}</nav>'
        + "\n".join(blocks)
    )



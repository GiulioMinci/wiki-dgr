# -*- coding: utf-8 -*-
"""Download real Prossima fragments and write preview documents."""
import re
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ORIGIN = "https://prossima.regione.umbria.it"
OUT = Path(__file__).resolve().parent.parent / "docs" / "kit" / "anteprime"
CSS = [
    f"{ORIGIN}/wp-content/themes/portale-regione-umbria/assets/css/bootstrap-italia.min.css",
    f"{ORIGIN}/wp-content/themes/portale-regione-umbria/assets/css/comuni.css",
    f"{ORIGIN}/wp-content/themes/portale-regione-umbria/assets/css/fonts.css",
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "wiki-dgr-anteprime"})
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read().decode("utf-8", "replace")


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class Grab(HTMLParser):
    """Capture the first element matching a predicate, keeping raw source."""

    def __init__(self, match):
        super().__init__(convert_charrefs=False)
        self.match = match
        self.buf = []
        self.depth = 0
        self.done = False
        self.html = ""

    def handle_starttag(self, tag, attrs):
        if self.done:
            return
        text = self.get_starttag_text()
        if tag in VOID:
            if self.depth:
                self.buf.append(text)
            elif self.match(tag, dict(attrs)):
                self.html = text
                self.done = True
            return
        if self.depth:
            self.buf.append(text)
            self.depth += 1
            return
        if self.match(tag, dict(attrs)):
            self.buf = [text]
            self.depth = 1

    def handle_startendtag(self, tag, attrs):
        if self.depth and not self.done:
            self.buf.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if not self.depth or self.done:
            return
        self.buf.append(f"</{tag}>")
        self.depth -= 1
        if self.depth == 0:
            self.html = "".join(self.buf)
            self.done = True

    def handle_data(self, data):
        if self.depth and not self.done:
            self.buf.append(data)

    def handle_entityref(self, name):
        if self.depth and not self.done:
            self.buf.append(f"&{name};")

    def handle_charref(self, name):
        if self.depth and not self.done:
            self.buf.append(f"&#{name};")

    def handle_comment(self, data):
        if self.depth and not self.done:
            self.buf.append(f"<!--{data}-->")


def first(html, match):
    parser = Grab(match)
    parser.feed(html)
    return parser.html


def has_class(attrs, name):
    classes = attrs.get("class", "").split()
    return name in classes


def clean(fragment):
    fragment = re.sub(r"\sdata-bs-autocomplete='[^']*'", "", fragment)
    fragment = re.sub(r'\sdata-bs-autocomplete="[^"]*"', "", fragment)
    fragment = re.sub(r'\sdata-cursor-ref="[^"]*"', "", fragment)
    fragment = re.sub(r"<script\b[^>]*>.*?</script>", "", fragment, flags=re.S | re.I)
    fragment = fragment.replace('href="/', f'href="{ORIGIN}/')
    fragment = fragment.replace("href='/", f"href='{ORIGIN}/")
    fragment = fragment.replace('src="/', f'src="{ORIGIN}/')
    fragment = fragment.replace("src='/", f"src='{ORIGIN}/")
    fragment = fragment.replace('srcset="/', f'srcset="{ORIGIN}/')
    return fragment.strip()


def document(fragment, sprite):
    links = "\n".join(f'  <link rel="stylesheet" href="{href}">' for href in CSS)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
{links}
  <style>
    html, body {{ margin: 0; height: auto; background: #fff; }}
    body {{ overflow-x: hidden; }}
  </style>
</head>
<body>
{sprite}
{fragment}
</body>
</html>
"""


WRAPS = {
    "titolo-sezione": '<div class="container py-4">@@</div>',
    "novita": '<div class="container py-4"><div class="row"><div class="col-12 col-lg-4">@@</div></div></div>',
    "leggi-tutte": '<div class="container py-3">@@</div>',
    "breadcrumb": '<div class="container py-3">@@</div>',
    "servizio": '<div class="container py-4"><div class="row"><div class="col-12 col-lg-6">@@</div></div></div>',
    "documento": '<div class="container py-4">@@</div>',
    "progetto": '<div class="container py-4"><div class="row"><div class="col-12 col-lg-4">@@</div></div></div>',
    "persona": '<div class="container py-4"><div class="row"><div class="col-12 col-lg-6">@@</div></div></div>',
    "valutazione": '<div class="container py-4">@@</div>',
}


def main():
    home = fetch(ORIGIN + "/")
    sprite = clean(first(home, lambda tag, attrs: tag == "svg" and "symbol" in home[home.find("<svg"):home.find("<svg") + 200] or "it-arrow-right" in "".join(attrs)))
    # The predicate above is wrong if symbol isn't in the start tag. Grab the svg that contains symbols.
    if "it-arrow-right" not in sprite:
        sprite = ""
        for match in re.finditer(r"<svg\b", home):
            chunk = first(home[match.start():], lambda tag, attrs: tag == "svg")
            if "it-arrow-right" in chunk:
                sprite = clean(chunk)
                break
    print("sprite", len(sprite))

    def by_id(node_id):
        return clean(first(home, lambda tag, attrs, node_id=node_id: attrs.get("id") == node_id))

    def by_class(tag_name, class_name, source=home):
        return clean(first(source, lambda tag, attrs, tag_name=tag_name, class_name=class_name: tag == tag_name and has_class(attrs, class_name)))

    slim = clean(first(home, lambda tag, attrs: has_class(attrs, "it-header-slim-wrapper")))
    header = (slim + "\n" + by_class("header", "it-header-wrapper")).strip()
    cut = header.find("<main")
    if cut > 0:
        header = header[:cut].strip()
    pieces = {
        "header": header,
        "hero": by_id("hero-ricerca-agid"),
        "titolo-sezione": by_id("titolo-notizie-home"),
        "novita": by_class("article", "novita-card") or by_class("div", "novita-card"),
        "argomento": by_id("argomenti-home"),
        "focus": by_id("immaginievidenza"),
        "campagna": by_id("campagne-home"),
        "footer": by_class("footer", "it-footer"),
    }
    # closing link inside notizie
    notizie = by_id("notizie-home")
    link = re.search(r"<p class=\"text-end[\s\S]*?</p>", notizie)
    pieces["leggi-tutte"] = link.group(0) if link else ""

    pages = {
        "scheda": "https://prossima.regione.umbria.it/novita/carlo-acutis-santo-labbraccio-dellumbria-nel-giorno-della-canonizzazione-in-piazza-san-pietro/",
        "servizi": ORIGIN + "/servizi/",
        "documenti": ORIGIN + "/documenti-e-dati/",
        "bandi": ORIGIN + "/bandi/",
        "eventi": ORIGIN + "/novita/?search=&tipo=evento",
        "progetti": ORIGIN + "/progetti/",
        "giunta": ORIGIN + "/amministrazione/giunta-regionale/",
    }
    fetched = {}
    for key, url in pages.items():
        try:
            fetched[key] = fetch(url)
            print("fetched", key, len(fetched[key]))
        except Exception as exc:
            print("fail", key, exc)

    if "scheda" in fetched:
        pieces["breadcrumb"] = by_class("div", "cmp-breadcrumbs", fetched["scheda"])
        pieces["valutazione"] = clean(first(fetched["scheda"], lambda tag, attrs: attrs.get("id") == "rating"))
    if "servizi" in fetched:
        pieces["servizio"] = by_class("div", "service-card", fetched["servizi"])
    if "documenti" in fetched:
        documento = ""
        source = fetched["documenti"]
        for match in re.finditer(r'<div class="card card-teaser', source):
            chunk = first(source[match.start():], lambda tag, attrs: tag == "div" and "card-teaser" in attrs.get("class", ""))
            if chunk and "it-clip" in chunk:
                documento = clean(chunk)
                break
        pieces["documento"] = documento
    if "progetti" in fetched:
        pieces["progetto"] = by_class("div", "progetto-card", fetched["progetti"]) or by_class("article", "progetto-card", fetched["progetti"])
    if "giunta" in fetched:
        pieces["persona"] = by_class("div", "politician-card", fetched["giunta"]) or by_class("article", "politician-card", fetched["giunta"])
        for klass in ("card-persona", "persona-card", "luogo-card", "card-luogo"):
            found = by_class("div", klass, fetched["giunta"]) or by_class("article", klass, fetched["giunta"])
            if found:
                print("giunta hit", klass, len(found))

    # buttons: real primary button from the hero, real chip from the news card
    button = re.search(r"<button class=\"btn btn-primary[\s\S]*?</button>", pieces.get("hero", ""))
    chip = re.search(r"<a class=\"chip[\s\S]*?</a>", pieces.get("novita", ""))
    outline = re.search(r"<a class=\"btn btn-outline[\s\S]*?</a>", pieces.get("hero", ""))
    bits = [part.group(0) for part in (button, outline, chip) if part]
    if bits:
        pieces["pulsanti"] = '<div class="d-flex flex-wrap align-items-center gap-3 p-3">' + "".join(bits) + "</div>"

    OUT.mkdir(parents=True, exist_ok=True)
    for key, fragment in pieces.items():
        print(key, len(fragment))
        if not fragment:
            continue
        shown = WRAPS[key].replace("@@", fragment) if key in WRAPS else fragment
        (OUT / f"{key}.html").write_text(document(shown, sprite), encoding="utf-8")
        (OUT / f"{key}.fragment.html").write_text(fragment, encoding="utf-8")


if __name__ == "__main__":
    main()

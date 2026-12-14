# -*- coding: utf-8 -*-
"""Component catalog: live preview plus HTML, in the Designers Italia pattern."""
from html import escape

SPRITE = """<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">
<symbol id="it-arrow-right" viewBox="0 0 24 24"><path d="M13.9 5.4l-.7.7 5.3 5.4H3v1h15.5l-5.3 5.4.7.7 6.6-6.6-6.6-6.6z"/></symbol>
<symbol id="it-clip" viewBox="0 0 24 24"><path d="M11 22c-1.6.1-2.9-1.2-3-2.8V6c0-2.2 1.8-4 4-4s4 1.8 4 4v10h-1V6c0-1.7-1.3-3-3-3S9 4.3 9 6v13c0 1.1.9 2 2 2s2-.9 2-2V8c0-.6-.4-1-1-1s-1 .4-1 1v8h-1V8c0-1.1.9-2 2-2s2 .9 2 2v11c.1 1.6-1.2 2.9-2.8 3H11z"/></symbol>
<symbol id="it-search" viewBox="0 0 24 24"><path d="M21.9 21.1L16 15.3c1.3-1.5 2-3.4 2-5.3 0-4.4-3.6-8-8-8s-8 3.6-8 8 3.6 8 8 8c1.9 0 3.8-.7 5.3-2l5.8 5.9.8-.8zM10 17c-3.9 0-7-3.1-7-7s3.1-7 7-7 7 3.1 7 7-3.1 7-7 7z"/></symbol>
<symbol id="it-user" viewBox="0 0 24 24"><path d="M12 13c2.2 0 4-1.8 4-4V6c0-2.2-1.8-4-4-4S8 3.8 8 6v3c0 2.2 1.8 4 4 4zM9 6c0-1.7 1.3-3 3-3s3 1.3 3 3v3c0 1.7-1.3 3-3 3s-3-1.3-3-3V6zm11 16h-1c0-3.9-3.1-7-7-7s-7 3.1-7 7H4c0-4.4 3.6-8 8-8s8 3.6 8 8z"/></symbol>
</svg>"""

PREVIEW_CSS = """
body { margin: 0; background: #fff; }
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


def _block(anchor, title, where, fragment, flush=False):
    srcdoc = escape(_doc(fragment), quote=True)
    code = _highlight(fragment)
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
        <iframe class="bd-frame" title="Anteprima: {escape(title)}" srcdoc="{srcdoc}"></iframe>
      </div>
    </div>
  </div>
  <div class="codebox">
    <div class="codebox__tools">
      <span>Codice</span>
      <label><input class="code-wrap" type="checkbox"> Mostra codice a capo</label>
      <button type="button" class="code-copy">Copia</button>
    </div>
    <pre class="codebox__pre"><code>{code}</code></pre>
  </div>
</section>
"""


HEADER = """
<header class="it-header-wrapper">
  <div class="it-header-slim-wrapper">
    <div class="container">
      <div class="it-header-slim-wrapper-content">
        <a class="navbar-brand" href="https://www.regione.umbria.it/home">Regione Umbria</a>
      </div>
    </div>
  </div>
  <div class="it-header-center-wrapper">
    <div class="container">
      <div class="it-header-center-content-wrapper">
        <div class="it-brand-wrapper">
          <a href="/">
            <img src="../img/regione-umbria.png" alt="Regione Umbria, Giunta regionale">
            <img src="../img/agenda-digitale.png" alt="Agenda digitale dell'Umbria 2030">
            <div class="it-brand-text">
              <div class="it-brand-title">Linee guida per il design dei siti della Regione Umbria</div>
            </div>
          </a>
        </div>
      </div>
    </div>
  </div>
  <div class="it-header-navbar-wrapper">
    <div class="container">
      <nav class="navbar navbar-expand-lg" aria-label="Navigazione principale">
        <ul class="navbar-nav">
          <li class="nav-item active"><a class="nav-link active" href="#"><span>Amministrazione</span></a></li>
          <li class="nav-item"><a class="nav-link" href="#"><span>Novità</span></a></li>
          <li class="nav-item"><a class="nav-link" href="#"><span>Servizi</span></a></li>
          <li class="nav-item"><a class="nav-link" href="#"><span>Documenti</span></a></li>
          <li class="nav-item"><a class="nav-link" href="#"><span>Argomenti</span></a></li>
        </ul>
      </nav>
    </div>
  </div>
</header>
"""

HERO = """
<section class="py-5" style="background:#2f475e" aria-label="Ricerca e contenuti in evidenza">
  <div class="container">
    <h2 class="text-white mb-3">Benvenuti</h2>
    <ul class="list-inline mb-3">
      <li class="list-inline-item me-2 mb-2"><a class="btn btn-outline-secondary bg-white text-dark border-0" href="#">Servizi</a></li>
      <li class="list-inline-item me-2 mb-2"><a class="btn btn-outline-secondary bg-white text-dark border-0" href="#">Bandi</a></li>
      <li class="list-inline-item me-2 mb-2"><a class="btn btn-outline-secondary bg-white text-dark border-0" href="#">Agenda digitale</a></li>
    </ul>
    <form class="bg-white shadow-lg rounded p-2 d-flex" role="search" action="#">
      <label class="visually-hidden" for="cerca-hero">Cerca contenuti</label>
      <input class="form-control me-2" id="cerca-hero" type="search" name="s" placeholder="Inizia a digitare">
      <button class="btn btn-primary" type="submit">Cerca</button>
    </form>
  </div>
</section>
"""

SECTION_TITLE = """
<div class="container py-3">
  <h2 class="text-center mb-0">Notizie</h2>
</div>
"""

NOVITA = """
<article class="card-wrapper novita-card">
  <div class="card no-after rounded border-0 bg-white shadow">
    <div class="px-3 pb-3">
      <div class="d-flex justify-content-between align-items-center mb-3 pt-4">
        <a class="chip chip-simple bg-success text-white text-decoration-none" href="#"><span class="chip-label text-white">Ambiente</span></a>
        <time class="novita-card__date" datetime="2026-03-12">12 MAR 2026</time>
      </div>
      <h3 class="novita-card__title mb-2"><a class="text-decoration-none text-dark" href="#">Apre il bando per i piccoli comuni</a></h3>
      <p class="novita-card__text">Sintesi in poche righe, abbastanza da capire se aprire la scheda.</p>
      <a class="novita-card__cta" href="#">LEGGI TUTTO
        <svg class="icon icon-xs ms-1" aria-hidden="true"><use href="#it-arrow-right"></use></svg>
      </a>
    </div>
  </div>
</article>
"""

MORE = """
<p class="text-end mb-0"><a href="#">Leggi tutte le notizie <span aria-hidden="true">➔</span></a></p>
"""

ARGOMENTO = """
<div class="row g-3">
  <div class="col-md-4">
    <div class="shadow p-3 bg-white rounded">
      <a class="text-decoration-none text-dark" href="#"><div class="h5 mb-0 text-center">Ambiente</div></a>
    </div>
  </div>
  <div class="col-md-4">
    <div class="shadow p-3 bg-white rounded">
      <a class="text-decoration-none text-dark" href="#"><div class="h5 mb-0 text-center">Salute</div></a>
    </div>
  </div>
  <div class="col-md-4">
    <div class="shadow p-3 bg-white rounded">
      <a class="text-decoration-none text-dark" href="#"><div class="h5 mb-0 text-center">Agricoltura</div></a>
    </div>
  </div>
</div>
"""

EVENTO = """
<article class="card card-bg card-img rounded shadow evento-card" style="max-width:24rem">
  <div class="img-responsive-wrapper">
    <div class="img-responsive img-responsive-panoramic">
      <figure class="img-wrapper mb-0">
        <img alt="" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='800' height='400'%3E%3Crect fill='%23007a52' width='800' height='400'/%3E%3C/svg%3E">
      </figure>
      <div class="card-calendar w-auto px-3 py-2 h-auto" aria-label="Data evento: 12 aprile 2026">
        <span class="card-date fs-5">12</span>
        <span class="card-day">aprile</span>
      </div>
    </div>
  </div>
  <div class="card-body p-4">
    <h3 class="evento-card__title"><a class="text-decoration-none text-dark" href="#">Giornate della prevenzione</a></h3>
    <p class="evento-card__text">A chi è rivolto e cosa succede, in due righe.</p>
    <a class="read-more" href="#">Leggi di più
      <svg class="icon" aria-hidden="true"><use href="#it-arrow-right"></use></svg>
    </a>
  </div>
</article>
"""

FOCUS = """
<div class="card-wrapper rounded px-3 bg-success shadow" style="max-width:22rem">
  <div class="card no-after rounded border-0 bg-success p-2">
    <h3 class="focus-cards-title h5"><a class="text-white text-decoration-none" href="#">Agenda digitale</a></h3>
    <p class="focus-cards-description">I progetti che cambiano il modo in cui la Regione eroga i servizi.</p>
    <a class="text-white text-decoration-none fw-semibold" href="#">LEGGI TUTTO</a>
  </div>
</div>
"""

CAMPAGNA = """
<a class="card card-img no-after position-relative d-block text-decoration-none" href="#" style="max-width:22rem">
  <img alt="" class="w-100" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='640' height='400'%3E%3Crect fill='%2300402b' width='640' height='400'/%3E%3C/svg%3E">
  <div class="card-overlay">Campagna di comunicazione istituzionale</div>
</a>
"""

FOOTER = """
<footer class="it-footer">
  <div class="it-footer-main">
    <div class="container py-4">
      <div class="it-brand-wrapper mb-4">
        <a class="d-flex align-items-center gap-3 text-white text-decoration-none" href="/">
          <img src="../img/regione-umbria.png" alt="Regione Umbria, Giunta regionale" style="height:2.6rem">
          <img src="../img/agenda-digitale.png" alt="Agenda digitale dell'Umbria 2030" style="height:2.6rem">
          <span class="h5 mb-0 text-white">Linee guida per il design dei siti della Regione Umbria</span>
        </a>
      </div>
      <div class="row">
        <div class="col-md-4">
          <h3 class="footer-heading-title h6">Amministrazione</h3>
          <ul class="footer-list">
            <li><a href="#">Organi di governo</a></li>
            <li><a href="#">Uffici</a></li>
          </ul>
        </div>
        <div class="col-md-4">
          <h3 class="footer-heading-title h6">Servizi</h3>
          <ul class="footer-list">
            <li><a href="#">Tutti i servizi</a></li>
            <li><a href="#">Accesso Unico</a></li>
          </ul>
        </div>
        <div class="col-md-4">
          <h3 class="footer-heading-title h6">Contatti</h3>
          <p class="mb-0">PEC: <a href="mailto:regione.giunta@postacert.umbria.it">regione.giunta@postacert.umbria.it</a></p>
        </div>
      </div>
    </div>
  </div>
</footer>
"""

BREADCRUMB = """
<nav class="breadcrumb-container" aria-label="Percorso di navigazione">
  <ol class="breadcrumb">
    <li class="breadcrumb-item"><a href="#">Home</a></li>
    <li class="breadcrumb-item"><a href="#">Novità</a></li>
    <li class="breadcrumb-item active" aria-current="page">Titolo della scheda</li>
  </ol>
</nav>
"""

BUTTONS = """
<div class="d-flex flex-wrap gap-2">
  <button class="btn btn-primary" type="button">Azione principale</button>
  <button class="btn btn-outline-primary" type="button">Azione secondaria</button>
  <a class="chip chip-simple bg-success text-white text-decoration-none" href="#"><span class="chip-label text-white">Ambiente</span></a>
</div>
"""

SERVIZIO = """
<div class="card shadow-sm px-4 pt-4 pb-4 rounded" style="max-width:36rem">
  <div class="card-header border-0 p-0">
    <a class="text-decoration-none fw-bold text-uppercase" href="#">Ambiente</a>
  </div>
  <div class="card-body p-0 my-2">
    <h3 class="t-primary h4"><a class="text-decoration-none" href="#">Chiedere un’autorizzazione</a></h3>
    <p class="mb-0">Sintesi di cosa permette di fare il servizio e a chi è rivolto.</p>
  </div>
</div>
"""

DOCUMENTO = """
<div class="card card-teaser shadow-sm p-4 rounded border border-light flex-nowrap">
  <svg class="icon" aria-hidden="true"><use href="#it-clip"></use></svg>
  <div class="card-body">
    <h3 class="h5 card-title"><a href="#">Delibera di approvazione del programma</a></h3>
    <p class="card-text mb-0">Descrizione breve del documento, senza il testo integrale.</p>
  </div>
</div>
"""

PROGETTO = """
<article class="card-wrapper rounded bg-white shadow p-3" style="max-width:28rem">
  <span class="chip chip-simple bg-success text-white"><span class="chip-label text-white">In corso</span></span>
  <h3 class="progetto-card__title mt-3"><a class="text-decoration-none text-dark" href="#">Rete dei punti digitali</a></h3>
  <p class="progetto-card__text">Cosa fa il progetto e per chi, in una frase.</p>
  <a class="progetto-card__cta" href="#">LEGGI TUTTO
    <svg class="icon icon-xs ms-1" aria-hidden="true"><use href="#it-arrow-right"></use></svg>
  </a>
</article>
"""

BANDO = """
<article class="card no-after rounded border-0 bg-white shadow px-3" style="max-width:32rem">
  <div class="d-flex align-items-center gap-2 pt-4 mb-3">
    <a class="chip chip-simple bg-success text-white text-decoration-none" href="#"><span class="chip-label text-white">Imprese</span></a>
    <span class="bando-date ms-auto">12 MAR 2026</span>
  </div>
  <h3 class="bando-title"><a class="text-decoration-none text-dark" href="#">Contributi per l’efficienza energetica</a></h3>
  <p class="bando-text"><span>Stato: </span><strong>ATTIVO</strong> <span class="ms-3">Giorni alla scadenza: </span><strong>24</strong></p>
  <p><a class="bando-cta" href="#">LEGGI TUTTO</a></p>
</article>
"""

UO = """
<div class="card card-teaser card-teaser-info rounded shadow-sm p-3" style="max-width:32rem">
  <div class="card-body">
    <p class="text-uppercase text-muted fw-bold mb-2">Direzione</p>
    <p class="card-title fw-semibold mb-0"><a class="text-decoration-none" href="#">Direzione regionale risorse</a></p>
  </div>
</div>
"""

PERSONA = """
<div class="card card-teaser rounded shadow-sm p-3" style="max-width:28rem">
  <div class="card-body">
    <h3 class="h5 t-primary"><a class="text-decoration-none" href="#">Maria Rossi</a></h3>
    <p>Direttrice</p>
    <a class="read-more" href="#">Ulteriori dettagli
      <svg class="icon ms-1" aria-hidden="true"><use href="#it-arrow-right"></use></svg>
    </a>
  </div>
</div>
"""

LUOGO = """
<div class="card card-bg rounded" style="max-width:32rem">
  <div class="card-header"><strong>Palazzo della Regione</strong></div>
  <div class="card-body">
    <p class="mb-1"><span class="fw-semibold">Indirizzo</span><br>Corso Vannucci 96, Perugia</p>
    <p class="mb-1"><span class="fw-semibold">Email</span><br><a href="mailto:urp@regione.umbria.it">urp@regione.umbria.it</a></p>
    <p class="mb-0"><span class="fw-semibold">Telefono</span><br><a href="tel:+390755041">075 5041</a></p>
  </div>
</div>
"""

VALUTA = """
<div class="card shadow card-wrapper" style="max-width:32rem" data-element="feedback">
  <div class="card-header border-0">
    <h2 class="h5 mb-0">Quanto sono chiare le informazioni su questa pagina?</h2>
  </div>
  <div class="card-body">
    <div class="d-flex gap-2" role="group" aria-label="Voto da 1 a 5">
      <button class="btn btn-outline-primary" type="button">1</button>
      <button class="btn btn-outline-primary" type="button">2</button>
      <button class="btn btn-outline-primary" type="button">3</button>
      <button class="btn btn-outline-primary" type="button">4</button>
      <button class="btn btn-primary" type="button">5</button>
    </div>
  </div>
</div>
"""

ITEMS = [
    ("header", "Header", "Tutte le pagine, sopra il contenuto. In home 2 sta sopra l’hero di ricerca.", HEADER, True),
    ("hero", "Hero di ricerca", "Home 2, prima sezione: immagine, link rapidi e campo di ricerca.", HERO, True),
    ("titolo-sezione", "Titolo di sezione", "Home 2, sopra notizie, argomenti, eventi, focus e campagne.", SECTION_TITLE, False),
    ("novita", "Card novità", "Home 2, sezione Notizie. La stessa card è negli elenchi delle novità.", NOVITA, False),
    ("leggi-tutte", "Link di chiusura sezione", "Home 2, in fondo a notizie, eventi e focus.", MORE, False),
    ("argomento", "Card argomento", "Home 2, sezione Argomenti.", ARGOMENTO, False),
    ("evento", "Card evento", "Home 2, sezione Eventi. La stessa card è negli elenchi.", EVENTO, False),
    ("focus", "Card focus", "Home 2, sezione Focus.", FOCUS, False),
    ("campagna", "Card campagna", "Home 2, carosello Campagne di comunicazione istituzionale.", CAMPAGNA, False),
    ("footer", "Footer", "Tutte le pagine, in chiusura.", FOOTER, True),
    ("breadcrumb", "Breadcrumb", "Pagine interne: scheda di una novità, di un servizio, di un documento.", BREADCRUMB, False),
    ("pulsanti", "Pulsanti e chip", "Pulsanti nelle schede e nell’hero. Il chip di argomento sta sulle card.", BUTTONS, False),
    ("servizio", "Card servizio", "Elenchi dei servizi e schede collegate, dopo la home.", SERVIZIO, False),
    ("documento", "Card documento", "Elenchi documenti e allegati in scheda.", DOCUMENTO, False),
    ("progetto", "Card progetto", "Elenchi progetti e pagine di un focus.", PROGETTO, False),
    ("bando", "Card bando", "Elenchi dei bandi.", BANDO, False),
    ("unita", "Card unità organizzativa", "Schede di uffici e riquadro «A cura di».", UO, False),
    ("persona", "Card persona", "Schede delle persone e riquadro «A cura di».", PERSONA, False),
    ("luogo", "Card luogo", "Schede dei luoghi. Sul sito la colonna a sinistra è la mappa.", LUOGO, False),
    ("valutazione", "Valutazione della pagina", "In fondo alle schede: novità, servizi, documenti, progetti.", VALUTA, False),
]


def body():
    toc = "\n".join(
        f'<a href="#{anchor}">{title}</a>' for anchor, title, *_rest in ITEMS
    )
    blocks = "\n".join(_block(*item) for item in ITEMS)
    return f"""<h1>Componenti</h1>
<p class="lead">Gli elementi usati sulla home di Prossima e nelle pagine che seguono. Per ciascuno: dove compare, l’anteprima e il codice HTML, come nelle guide di Designers Italia.</p>
<p>I testi sono di esempio. L’header usa i loghi della Regione e dell’Agenda digitale, il verde <code>#007A52</code> e la fascia <code>#00402B</code>.</p>
<nav class="toc" aria-label="Componenti">{toc}</nav>
{blocks}
"""

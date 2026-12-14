# -*- coding: utf-8 -*-
"""Generate the static pages. Run from anywhere: python scripts/build_site.py"""
from pathlib import Path

from componenti import GROUPS, overview, body as group_body

ROOT = Path(__file__).resolve().parent.parent / "docs"

NAV = [
    ("group", "Guide"),
    ("home", "Introduzione", "index.html"),
    ("uf", "UmbriaFacile", "umbria-facile/index.html"),
    ("au", "Accesso Unico", "accesso-unico/index.html"),
    ("group", "Design"),
    ("regole", "Regole", "design/index.html"),
    ("identita", "Identità e header", "design/identita/index.html"),
    ("esempi", "Esempi di siti", "design/esempi/index.html"),
    ("pagine", "Pagine e menu", "design/navigazione/index.html"),
    ("schede", "Schede e card", "design/schede/index.html"),
    ("kit", "Componenti", "kit/index.html"),
    ("kit-navigazione", "Navigazione", "kit/navigazione/index.html", "deep"),
    ("kit-card", "Card", "kit/card/index.html", "deep"),
    ("kit-form", "Form", "kit/form/index.html", "deep"),
    ("kit-interfaccia", "Interfaccia", "kit/interfaccia/index.html", "deep"),
    ("verifica", "Verifica e nulla osta", "design/conformita/index.html"),
]


def href(from_rel, to_rel):
    start = Path(from_rel).parent
    return Path(__import__("os").path.relpath(to_rel, start)).as_posix()


def topnav_html(from_rel, current):
    design_keys = {"regole", "identita", "esempi", "pagine", "schede", "kit", "verifica"}
    design_keys.update(f"kit-{gid}" for gid, _title, _lead, _items in GROUPS)
    items = [
        ("home", "Introduzione", "index.html"),
        ("uf", "UmbriaFacile", "umbria-facile/index.html"),
        ("au", "Accesso Unico", "accesso-unico/index.html"),
        ("design", "Design", "design/index.html"),
    ]
    parts = ['<nav class="mainnav" aria-label="Sezioni">']
    for key, label, target in items:
        on = key == current or (key == "design" and current in design_keys)
        current_attr = ' aria-current="page"' if on else ""
        parts.append(f'<a href="{href(from_rel, target)}"{current_attr}>{label}</a>')
    parts.append("</nav>")
    return "".join(parts)


def nav_html(from_rel, current):
    parts = ["<nav>"]
    for item in NAV:
        if item[0] == "group":
            parts.append(f'<p class="group">{item[1]}</p>')
            continue
        key, label, target = item[:3]
        classes = []
        if key not in ("home", "uf", "au"):
            classes.append("sub")
        if len(item) > 3:
            classes.append(item[3])
        current_attr = ' aria-current="page"' if key == current else ""
        cls = f' class="{" ".join(classes)}"' if classes else ""
        parts.append(
            f'<div{cls}><a href="{href(from_rel, target)}"{current_attr}>{label}</a></div>'
        )
    parts.append("</nav>")
    return "\n".join(parts)


def crumb_html(from_rel, current):
    group = ""
    label = "Introduzione"
    for item in NAV:
        if item[0] == "group":
            group = item[1]
            continue
        if item[0] == current:
            label = item[1]
            break
    home = href(from_rel, "index.html")
    if current == "home":
        return f'<nav class="crumb" aria-label="Percorso"><span aria-current="page">Inizio</span></nav>'
    tail = f'<span aria-current="page">{label}</span>'
    if current.startswith("kit-"):
        kit = href(from_rel, "kit/index.html")
        tail = f'<a href="{kit}">Componenti</a><span class="sep" aria-hidden="true">›</span>{tail}'
    return (
        f'<nav class="crumb" aria-label="Percorso">'
        f'<a href="{home}">Inizio</a>'
        f'<span class="sep" aria-hidden="true">›</span>'
        f'<span>{group}</span>'
        f'<span class="sep" aria-hidden="true">›</span>'
        f'{tail}'
        f'</nav>'
    )


def page(rel, key, title, body):
    css = href(rel, "css/style.css")
    home = href(rel, "index.html")
    logo_regione = href(rel, "img/regione-umbria.png")
    logo_agenda = href(rel, "img/agenda-digitale.png")
    html = f"""<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} — Linee guida design siti Regione Umbria</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@400;500&family=Titillium+Web:wght@400;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{css}?v=10">
</head>
<body>
  <a class="skip" href="#contenuto">Vai al contenuto</a>
  <header class="top">
    <div class="slim">
      <div class="band">
        <a href="https://www.regione.umbria.it/home">Regione Umbria</a>
      </div>
    </div>
    <div class="center">
      <div class="band">
        <a class="brand" href="{home}">
          <img class="regione" src="{logo_regione}" alt="Regione Umbria, Giunta regionale">
          <img class="agenda" src="{logo_agenda}" alt="Agenda digitale dell'Umbria 2030">
          <span class="sitename">Linee guida per il design dei siti della Regione Umbria</span>
        </a>
      </div>
    </div>
    <div class="menubar">
      <div class="band">
        {topnav_html(rel, key)}
      </div>
    </div>
  </header>
  <div class="shell">
    <div class="frame">
      <aside class="nav">
        <button class="nav-toggle" type="button" aria-expanded="false">Indice</button>
        {nav_html(rel, key)}
      </aside>
      <main class="content" id="contenuto">
        {crumb_html(rel, key)}
        {body}
        <footer class="colophon">Testo di lavoro, in forma semplificata. Non sostituisce le specifiche quando saranno approvate.</footer>
      </main>
    </div>
  </div>
  <script>
    var btn = document.querySelector(".nav-toggle");
    var nav = document.querySelector(".nav");
    btn.addEventListener("click", function () {{
      var open = nav.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    }});
    function fitFrame(frame) {{
      try {{
        var doc = frame.contentDocument;
        if (!doc || !doc.body) return;
        var box = frame.parentElement;
        var preview = frame.closest(".anteprima");
        var size = preview.getAttribute("data-size") || "full";
        var inner = size === "mobile" ? 360 : size === "tablet" ? 768 : 1280;
        var avail = box.clientWidth;
        if (!avail) return;
        frame.style.width = inner + "px";
        frame.style.height = "2400px";
        var h = doc.body.scrollHeight;
        var scale = inner > avail ? avail / inner : 1;
        frame.style.height = h + "px";
        frame.style.transformOrigin = "top left";
        frame.style.transform = "scale(" + scale + ")";
        box.style.height = Math.ceil(h * scale) + "px";
      }} catch (e) {{}}
    }}
    document.querySelectorAll("iframe.bd-frame").forEach(function (frame) {{
      frame.addEventListener("load", function () {{
        fitFrame(frame);
        setTimeout(function () {{ fitFrame(frame); }}, 400);
        setTimeout(function () {{ fitFrame(frame); }}, 1200);
      }});
    }});
    window.addEventListener("resize", function () {{
      document.querySelectorAll("iframe.bd-frame").forEach(fitFrame);
    }});
    document.querySelectorAll(".anteprima").forEach(function (box) {{
      box.querySelectorAll(".viewports button").forEach(function (button) {{
        button.addEventListener("click", function () {{
          box.setAttribute("data-size", button.getAttribute("data-size"));
          box.querySelectorAll(".viewports button").forEach(function (item) {{
            item.setAttribute("aria-pressed", item === button ? "true" : "false");
          }});
          fitFrame(box.querySelector("iframe"));
        }});
      }});
    }});
    document.querySelectorAll(".codebox").forEach(function (box) {{
      var pre = box.querySelector("pre");
      var toggle = box.querySelector(".code-toggle");
      if (toggle) {{
        toggle.addEventListener("click", function () {{
          var open = box.classList.toggle("is-open");
          pre.hidden = !open;
          toggle.setAttribute("aria-expanded", open ? "true" : "false");
          toggle.textContent = open ? "Nascondi codice" : "Mostra codice";
        }});
      }}
      var wrap = box.querySelector(".code-wrap");
      if (wrap) {{
        wrap.addEventListener("change", function () {{
          pre.classList.toggle("is-wrap", wrap.checked);
        }});
      }}
      var copy = box.querySelector(".code-copy");
      if (copy) {{
        copy.addEventListener("click", function () {{
          var lines = box.querySelectorAll(".src");
          var text = Array.prototype.map.call(lines, function (line) {{
            return line.textContent;
          }}).join("\\n");
          navigator.clipboard.writeText(text).then(function () {{
            copy.textContent = "Copiato";
            setTimeout(function () {{ copy.textContent = "Copia"; }}, 1500);
          }});
        }});
      }}
    }});
  </script>
</body>
</html>
"""
    dest = ROOT / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    print(rel)


HOME = r"""
<h1>Siti e servizi digitali</h1>
<p class="lead">Qui trovi le indicazioni per pubblicare un servizio su UmbriaFacile o Accesso Unico e per realizzare i siti dell’amministrazione regionale.</p>
<div class="banner">Questa è una bozza di lavoro: i contenuti sono stati riordinati e semplificati, senza modificarne il significato.</div>
<div class="cards">
  <a class="tile" href="umbria-facile/index.html"><strong>UmbriaFacile</strong><span>Come un servizio entra nell’app, chi lo valuta e chi lo pubblica.</span></a>
  <a class="tile" href="accesso-unico/index.html"><strong>Accesso Unico</strong><span>Come un servizio entra nel portale, tra scheda informativa e modulo.</span></a>
  <a class="tile" href="design/index.html"><strong>Design</strong><span>Cosa è obbligatorio nei siti: identità, menu, schede e card.</span></a>
</div>
<h2>Da dove iniziare</h2>
<ul>
  <li>Vai a <a href="umbria-facile/index.html">UmbriaFacile</a> per capire come proporre e pubblicare un servizio nell’app.</li>
  <li>Vai a <a href="accesso-unico/index.html">Accesso Unico</a> per pubblicare un servizio nel portale e distinguere le informazioni dalla procedura online.</li>
  <li>Vai a <a href="design/index.html">Design</a> per progettare siti e interfacce: trovi le regole comuni e i modelli di schede e card.</li>
  <li>Vai a <a href="design/esempi/index.html">Esempi di siti</a> per vedere homepage già online e alcuni esempi teorici.</li>
  <li>Vai a <a href="kit/index.html">Componenti</a> per vedere header e card con Bootstrap Italia, come sul sito Prossima.</li>
</ul>
<p>Le tre sezioni sono collegate. Per esempio, le regole di design spiegano come presentare un servizio; le sezioni Accesso Unico e UmbriaFacile spiegano come pubblicarlo nei rispettivi canali.</p>
<h2>Come leggere le regole di design</h2>
<p>Le etichette indicano quanto è vincolante ogni regola.</p>
<ul>
  <li><span class="badge deve">Deve</span> è obbligatorio. Se manca, il sito non è conforme.</li>
  <li><span class="badge dovrebbe">Dovrebbe</span> è il modo consigliato. Ci si può discostare solo con una motivazione, senza toccare gli obblighi.</li>
  <li><span class="badge puo">Può</span> è una scelta del soggetto.</li>
  <li><span class="badge no">Non deve</span> è un divieto.</li>
</ul>
<p>Figure ed esempi mostrano un modo possibile. Non impongono un layout.</p>
"""

UF = r"""
<h1>UmbriaFacile</h1>
<p class="lead">UmbriaFacile è l’app regionale che raccoglie i servizi digitali per cittadini e imprese.</p>
<h2>A cosa serve</h2>
<p>L’app offre un unico punto di accesso ai servizi interattivi, pensato prima di tutto per lo smartphone. Le strutture della Giunta e gli altri enti regionali non pubblicano app separate per i servizi al cittadino, a meno che non ci sia un vincolo tecnico documentato. Per gli altri servizi, la scelta viene valutata caso per caso.</p>
<h2>A chi si applica</h2>
<p>Queste indicazioni valgono per la Regione e per gli enti collegati: agenzie, enti strumentali, organismi controllati, aziende sanitarie ed enti del servizio sanitario regionale. Non riguardano i siti dedicati esclusivamente alla cultura o al turismo.</p>
<h2>Chi fa cosa</h2>
<div class="table-wrap">
<table>
  <thead><tr><th>Chi</th><th>Compito</th></tr></thead>
  <tbody>
    <tr><td>Responsabile per la trasformazione digitale (RTD)</td><td>Indirizzi, priorità, standard e coordinamento.</td></tr>
    <tr><td>Ufficio dell’RTD</td><td>Evoluzione dell’app, integrazioni, interoperabilità, manutenzione d’insieme. Affianca chi propone un servizio.</td></tr>
    <tr><td>Struttura owner</td><td>È proprietaria del servizio e dei dati. Aggiorna le informazioni, risponde del trattamento dei dati e della manutenzione del contenuto.</td></tr>
    <tr><td>Dirigente del sistema informativo socio-sanitario</td><td>Coordina gli owner in ambito socio-sanitario.</td></tr>
    <tr><td>DPO</td><td>Privacy, informativa e valutazione d’impatto.</td></tr>
    <tr><td>Servizio cybersicurezza, con PuntoZero</td><td>Sicurezza e rischi informatici.</td></tr>
    <tr><td>PuntoZero</td><td>Unico soggetto che realizza e gestisce la piattaforma e l’interfaccia comune, e che pubblica sugli store.</td></tr>
  </tbody>
</table>
</div>
<h2>Comitato di valutazione</h2>
<p>Il comitato decide quali servizi ammettere, assegna le priorità e segue il lavoro fino alla pubblicazione. Ne fanno parte almeno:</p>
<ul>
  <li>RTD o un delegato, che coordina;</li>
  <li>PuntoZero, tramite il responsabile della commessa;</li>
  <li>un rappresentante della data governance;</li>
  <li>il servizio regionale della sicurezza informatica;</li>
  <li>il DPO della Regione.</li>
</ul>
<p>Dopo la pubblicazione, il comitato continua a seguire il servizio e gli interventi necessari per migliorarlo.</p>
<h2>Criteri per entrare in app</h2>
<ul>
  <li><strong>Niente app parallele.</strong> Il servizio al cittadino si integra in UmbriaFacile.</li>
  <li><strong>Bisogno delle persone.</strong> Hanno la precedenza i servizi più utili e più richiesti. Si considerano il numero di persone coinvolte, le richieste già ricevute, i processi ancora analogici, i problemi dell’esperienza attuale e l’eventuale rilievo nazionale.</li>
  <li><strong>Costi e fattibilità.</strong> Si valutano insieme utilità, complessità, tempi, dipendenze da sistemi esterni, costi di sviluppo e gestione e riduzione del lavoro manuale.</li>
  <li><strong>Architettura.</strong> Si preferiscono piattaforma, cloud e microservizi, in linea con UmbriaFacile.</li>
  <li><strong>Dati.</strong> Si verifica se i dati ci sono già, se sono di qualità, se esistono API, di chi sono e quali adempimenti servono.</li>
  <li><strong>Sicurezza e interoperabilità.</strong> Si guarda a autenticazione, pagamenti, protocollo, notifiche, back-office, privacy.</li>
  <li><strong>Inclusione.</strong> Il servizio è accessibile e rispetta i diritti digitali.</li>
</ul>
<p>Si può fare eccezione solo per portali con vincoli tecnici particolarmente complessi o per servizi culturali e turistici. Il comitato deve motivare la scelta in una relazione tecnica.</p>
<p>Se le proposte sono molte, la priorità dipende dal numero di persone coinvolte, dall’uso previsto, dal tempo risparmiato, dagli obblighi di legge, dalla semplicità del processo, dal livello di digitalizzazione, dai costi e dalle integrazioni già disponibili.</p>
<h2>I quattro passi</h2>
<p>Prima di avviare lo sviluppo, il comitato verifica quattro aspetti.</p>
<ol class="steps">
  <li>
    <h3>Conformità</h3>
    <p>Si chiariscono responsabilità, titolarità dei dati, finanziamento, budget e requisiti di sicurezza, compresa l’eventuale autenticazione. Chi propone il servizio presenta anche una relazione sulla privacy fin dalla progettazione.</p>
  </li>
  <li>
    <h3>Fattibilità tecnica</h3>
    <p>Si definisce come integrare il servizio nell’infrastruttura: si verifica se dati e API sono già disponibili e adeguati o se serve un livello intermedio. Le nuove API seguono gli standard nazionali e internazionali; quelle esistenti devono rispettare anche i requisiti di sicurezza di UmbriaFacile.</p>
  </li>
  <li>
    <h3>Esperienza d’uso</h3>
    <p>Si disegna l’interfaccia con mockup. Il servizio referente la approva. Il disegno segue le linee guida AgID, l’accessibilità e la coerenza con il modello <a href="../design/index.html">Prossima</a>. Sull’app non si copiano menu e header dei siti: valgono identità, accessibilità e coerenza dell’esperienza.</p>
  </li>
  <li>
    <h3>Accordi</h3>
    <p>Gli accordi di servizio coprono privacy e costi (chi paga sviluppo e gestione). Vanno stipulati entro due mesi dalla messa in produzione.</p>
  </li>
</ol>
<h2>Realizzazione</h2>
<p>Dopo il via del comitato, il fabbisogno entra nel Piano digitale regionale triennale. A operare è la struttura utente: è il responsabile del procedimento e il titolare del dato, trova il budget e stipula la convenzione esecutiva con PuntoZero.</p>
<p>PuntoZero prepara un piano operativo con le specifiche, i deliverable (compreso il codice sorgente e l’aggiornamento sul repository regionale), le professionalità e i costi di gestione a regime. Il piano resta allineato a quanto deciso nei quattro passi.</p>
<p>Per definire il fabbisogno e arrivare all’offerta, la struttura è affiancata dall’Ufficio dell’RTD.</p>
<h2>Collaudo</h2>
<p>Prima della pubblicazione, il servizio viene provato in un ambiente di pre-produzione. La struttura responsabile controlla il processo; un referente tecnico del comitato verifica gli aspetti tecnici e di design.</p>
<ul>
  <li>L’esperienza d’uso rispetta le linee guida AgID, l’accessibilità, Prossima, il design system .italia, e quanto approvato al passo 3.</li>
  <li>Cybersicurezza e DPO validano protezione e trattamento dei dati.</li>
</ul>
<h2>Pubblicazione</h2>
<p>Dopo l’approvazione formale della struttura responsabile, PuntoZero integra il servizio nell’app e invia l’aggiornamento ad App Store e Play Store. La data di pubblicazione dipende anche dai tempi di revisione degli store.</p>
<h2>Quando è online</h2>
<p>La struttura responsabile continua a occuparsi del servizio, dei dati e delle informazioni pubblicate. PuntoZero e i servizi ICT gestiscono piattaforma, rete e sicurezza. Deve inoltre essere sempre disponibile un canale per segnalare problemi e malfunzionamenti, con tempi di risposta adeguati.</p>
"""

AU = r"""
<h1>Accesso Unico</h1>
<p class="lead">Accesso Unico è il portale dove cittadini e imprese trovano i servizi regionali e, quando possibile, presentano le pratiche online.</p>
<p>Il portale è disponibile su <a href="https://accessounico.regione.umbria.it/">accessounico.regione.umbria.it</a>. Le schede già presenti nel catalogo non vanno duplicate negli altri siti: è sufficiente collegarle.</p>
<h2>A chi si applica</h2>
<p>Le indicazioni valgono per la Regione, le agenzie, gli enti strumentali, gli organismi controllati, le aziende sanitarie e gli enti del servizio sanitario regionale.</p>
<p>Nel rispetto della loro autonomia, valgono anche per enti locali, consorzi e associazioni, per le loro agenzie, per i concessionari di servizi pubblici e per i privati che svolgono attività di interesse pubblico nelle materie regionali. Il Consiglio regionale le applica secondo la propria autonomia.</p>
<p>Restano fuori, come eccezione da motivare, i siti dedicati solo a cultura e turismo.</p>
<h2>Com’è fatto un servizio</h2>
<p>Ogni servizio è composto da una parte informativa e, quando prevista, da una procedura online.</p>
<h3>Scheda informativa</h3>
<p>Spiega che cos’è il servizio, quali norme lo regolano, qual è l’ufficio competente, quali sono i tempi e gli eventuali costi. La prepara l’Ufficio dell’RTD insieme all’ufficio competente, anche quando la pratica viene presentata altrove. I campi da usare sono quelli della <a href="../design/schede/index.html#servizio">tipologia Servizio</a>.</p>
<h3>Servizio digitale</h3>
<p>È la procedura con cui si compila e si invia la pratica. Può funzionare in due modi.</p>
<ol>
  <li><strong>Sportello di Accesso Unico.</strong> È adatto alle richieste più semplici, con modulo, allegati ed eventuali pagamenti. La persona compila il PDF senza uscire dal portale e ritrova le pratiche inviate nell’area riservata. Lo sportello non comprende un sistema completo per gestire l’istruttoria.</li>
  <li><strong>Collegamento a un altro portale.</strong> Se l’istruttoria è complessa o se esiste già un gestionale, come SUAPE o un portale di settore, la scheda rimanda direttamente a quel sistema.</li>
</ol>
<h2>Chi fa cosa</h2>
<div class="table-wrap">
<table>
  <thead><tr><th>Chi</th><th>Compito</th></tr></thead>
  <tbody>
    <tr><td>RTD</td><td>Governance del portale, indirizzi e coordinamento. Scoraggia i servizi isolati.</td></tr>
    <tr><td>Ufficio dell’RTD</td><td>Evoluzione della piattaforma, integrazioni, sicurezza, interoperabilità. Prepara la scheda informativa. È l’unico che pubblica in produzione, con il fornitore. In esercizio tiene la responsabilità operativa e amministrativa del portale.</td></tr>
    <tr><td>Struttura owner</td><td>Responsabile del procedimento e del trattamento dei dati. Aggiorna le informazioni del proprio servizio.</td></tr>
    <tr><td>DPO</td><td>Privacy del portale, informativa e valutazione d’impatto, in particolare per la parte nativa.</td></tr>
    <tr><td>Fornitore</td><td>Funzionamento tecnico, sicurezza, rischi e collegamenti con sistemi esterni.</td></tr>
    <tr><td>Servizio protocollo e conservazione</td><td>Protocollazione delle pratiche in ingresso, smistamento e conservazione a norma.</td></tr>
  </tbody>
</table>
</div>
<h2>Chi valuta i nuovi servizi</h2>
<p>Qualsiasi servizio della Regione o degli enti collegati può essere proposto. A valutarlo è un gruppo composto almeno da:</p>
<ul>
  <li>RTD o un delegato;</li>
  <li>un rappresentante della data governance;</li>
  <li>il DPO, per la parte nativa.</li>
</ul>
<p>Il gruppo esamina le richieste, stabilisce le priorità e continua a seguire il servizio dopo la pubblicazione.</p>
<h2>Criteri</h2>
<ul>
  <li><strong>Bisogno delle persone.</strong> Si considerano il numero di persone coinvolte, le richieste già ricevute, i processi ancora cartacei, i limiti dei servizi digitali esistenti, l’utilità per pubblici specifici e l’eventuale rilievo nazionale.</li>
  <li><strong>Gestione dell’istruttoria.</strong> Quando serve un’istruttoria, si verifica prima se può bastare una piattaforma esistente. Solo in seguito si valuta un nuovo sistema collegato allo sportello. L’ufficio prepara comunque un’analisi di costi e benefici, individua i fondi e segue l’inserimento nel Piano digitale regionale triennale.</li>
  <li><strong>Costi e fattibilità.</strong> Priorità per chi usa il servizio, complessità, tempi, terze parti, costi di realizzazione e di esercizio.</li>
  <li><strong>Eccezioni.</strong> Solo per un vincolo tecnico di un portale molto complesso, o per cultura e turismo, con relazione tecnica.</li>
</ul>
<h2>I tre passi</h2>
<ol class="steps">
  <li>
    <h3>Conformità</h3>
    <p>Si controllano i criteri amministrativi, economici e funzionali.</p>
  </li>
  <li>
    <h3>Fattibilità tecnica</h3>
    <p>Si guarda soprattutto la complessità e il bisogno di back-office.</p>
  </li>
  <li>
    <h3>Accordi</h3>
    <p>Si definiscono responsabilità, adempimenti sulla privacy e ripartizione dei costi. Gli accordi vanno conclusi entro due mesi dalla messa in produzione.</p>
  </li>
</ol>
<p>A differenza dell’app, qui non c’è un passo separato di disegno dell’interfaccia. La scheda e il modulo seguono comunque le <a href="../design/schede/index.html#servizio">regole di design del servizio</a>.</p>
<h2>Realizzazione</h2>
<ol>
  <li>Si compila la scheda informativa.</li>
  <li>Si digitalizza il modulo, se la pratica nasce nello sportello.</li>
  <li>Si prova in collaudo.</li>
</ol>
<p>Il percorso è coordinato dall’Ufficio dell’RTD, che supporta l’ufficio anche verso il fornitore.</p>
<h2>Collaudo e uscita</h2>
<p>Prima della pubblicazione si verifica, anche in momenti diversi:</p>
<ul>
  <li>che la scheda informativa sia completa e corretta;</li>
  <li>che il modulo nativo sia completo e corretto, oppure che il link al portale esterno sia quello giusto.</li>
</ul>
<p>Il collaudo si svolge in pre-produzione. Dopo l’approvazione dell’ufficio competente, la pubblicazione viene eseguita dall’Ufficio dell’RTD insieme al fornitore. Le singole strutture non possono pubblicare in autonomia.</p>
<h2>Quando è online</h2>
<p>L’Ufficio dell’RTD gestisce il portale sul piano operativo e amministrativo. La struttura responsabile continua a occuparsi del trattamento dei dati, mentre il fornitore garantisce continuità, sicurezza e collegamenti con i sistemi esterni. Le segnalazioni degli utenti devono essere raccolte e gestite in tempi adeguati.</p>
"""

REGOLE = r"""
<h1>Regole di design</h1>
<p class="lead">Prossima è il modello di design per i siti e i servizi digitali della Regione Umbria e degli enti collegati. Nasce dal design system .italia.</p>
<p>In questa sezione trovi gli elementi obbligatori e le regole per organizzare contenuti e card. Per tutto ciò che non è specificato qui, valgono le <a href="https://designers.italia.it/">linee guida di design AgID</a> e il <a href="https://designers.italia.it/design-system/componenti/">design system .italia</a>.</p>
<h2>A chi si applica</h2>
<p>Le regole valgono per la Regione, le agenzie, gli enti strumentali, gli organismi controllati, le aziende sanitarie e gli enti del servizio sanitario regionale. Riguardano siti istituzionali e tematici, portali di servizio, siti di progetto, evento o campagna e, più in generale, i servizi digitali rivolti a cittadini, imprese e pubbliche amministrazioni.</p>
<ul>
  <li>Intranet, gestionali e strumenti per utenti interni: identità, architettura dell’informazione e componenti solo per le parti che servono davvero.</li>
  <li>App native: identità, accessibilità, usabilità e coerenza dell’esperienza. Menu e componenti pensati per i siti non si copiano sull’app. Il percorso di pubblicazione è in <a href="../umbria-facile/index.html">UmbriaFacile</a>.</li>
  <li>Prototipi e ambienti di prova, se non erogano servizi al pubblico, sono fuori da queste regole e dal nulla osta. Quando vanno in esercizio, le regole tornano a valere.</li>
  <li>Restano sempre accessibilità, sicurezza, protezione dei dati e interoperabilità, quando la legge li chiede.</li>
</ul>
<h2>Sito tematico e portale di servizio</h2>
<p><strong>Sito tematico.</strong> Raccoglie notizie, eventi, documenti e approfondimenti su un tema o un programma. Non serve a presentare una pratica: per farlo rimanda ad Accesso Unico o a un portale di servizio.</p>
<p><strong>Portale di servizio.</strong> Permette di svolgere operazioni come presentare una pratica, autenticarsi, prenotare, pagare o consultare un fascicolo. Anche un sito tematico diventa un portale di servizio se offre soprattutto funzioni operative: conta ciò che permette di fare, non il nome.</p>
<p>In entrambi i casi gli obblighi di questa sezione restano.</p>
<h2>Cosa è obbligatorio</h2>
<ul>
  <li><span class="badge deve">Deve</span> il carattere Titillium Web;</li>
  <li><span class="badge deve">Deve</span> l’header con il segno del soggetto a sinistra e il suo nome accessibile, più la barra «Regione Umbria»;</li>
  <li><span class="badge deve">Deve</span> il contrasto e l’accessibilità WCAG 2.1, livelli A e AA;</li>
  <li><span class="badge deve">Deve</span> l’uso delle <a href="schede/index.html">tipologie di contenuto e delle card</a>, con i campi obbligatori quando il contenuto c’entra;</li>
  <li><span class="badge deve">Deve</span> il design responsive, senza perdere contenuti o funzioni essenziali;</li>
  <li><span class="badge deve">Deve</span> un indirizzo sotto <code>regione.umbria.it</code> per i siti nuovi;</li>
  <li><span class="badge deve">Deve</span> il <a href="conformita/index.html">nulla osta</a> dell’Ufficio dell’RTD nei casi previsti.</li>
</ul>
<h2>Cosa è consigliato</h2>
<ul>
  <li><span class="badge dovrebbe">Dovrebbe</span> la palette regionale, salvo un’altra palette motivata e valutata dall’Ufficio dell’RTD;</li>
  <li><span class="badge dovrebbe">Dovrebbe</span> lo stile dei componenti di Bootstrap Italia, qualunque sia la tecnologia;</li>
  <li><span class="badge dovrebbe">Dovrebbe</span> il menu in cinque voci: Amministrazione, Novità, Servizi, Documenti e dati, Argomenti;</li>
  <li><span class="badge dovrebbe">Dovrebbe</span> descrivere i servizi con il profilo nazionale CPSV-AP_IT. Diventa obbligatorio solo quando una specifica tecnica di interoperabilità lo impone;</li>
  <li><span class="badge dovrebbe">Dovrebbe</span> puntare all’<a href="../accesso-unico/index.html">Accesso Unico</a> invece di duplicare le schede servizio.</li>
</ul>
<p>Si <span class="badge puo">possono</span> aggiungere altri componenti del design system .italia, purché gli obblighi restino rispettati. Il sito <span class="badge no">non deve</span> usare un indirizzo o un’identità visiva non conformi, salvo i periodi transitori previsti per i domini.</p>
<h2>Tecnologia</h2>
<p>Non è obbligatorio usare un CMS, un framework o un linguaggio specifico. Contano il risultato, la struttura delle informazioni e l’accessibilità. La Regione mette a disposizione un <a href="https://github.com/RegioneUmbria-RCB/design-umbria-prossima-wordpress-theme">tema WordPress</a>, ma il suo uso è facoltativo.</p>
<p>Per i servizi che entrano in UmbriaFacile o nell’Accesso Unico restano i vincoli tecnici di quelle sezioni (piattaforma, API, fornitore, store).</p>
<h2>Dominio</h2>
<p>Un sito nuovo usa un nome del tipo <code>nome.regione.umbria.it</code>: lettere minuscole, cifre, trattini. Il nome è breve, chiaro e stabile. Esempi: <code>arpa.regione.umbria.it</code>, <code>usl2.regione.umbria.it</code>, <code>umbriafacile.regione.umbria.it</code>.</p>
<p>I domini storici esterni possono restare in una fase di passaggio. A un rifacimento si porta il sito sotto il dominio regionale, salvo un impedimento tecnico o normativo motivato. Anche in quel caso la barra in alto indica «Regione Umbria» e linka il sito istituzionale. Il dominio non sostituisce l’identità di chi è titolare del sito.</p>
<h2>Accessibilità</h2>
<p><span class="badge deve">Deve</span> essere rispettata in progettazione, sviluppo, contenuti, verifica e manutenzione. Riferimenti: direttiva europea 2016/2102, legge 4/2004, linee guida AgID, WCAG 2.1 livelli A e AA, norma UNI CEI EN 301549.</p>
<p>Usare un componente «già accessibile» non basta: si verifica il sito vero. In particolare: contrasto, struttura semantica, uso da tastiera, focus visibile, tecnologie assistive, alternative testuali, etichette dei moduli, messaggi di errore comprensibili, testo che si può ingrandire, documenti accessibili.</p>
<p>Vanno pubblicati, quando la legge lo chiede, la dichiarazione di accessibilità e un modo per segnalare i problemi. Una lettura vocale aggiuntiva può esserci, ma non sostituisce questi requisiti.</p>
<h2>Responsive</h2>
<p>Il sito deve funzionare su computer, tablet e smartphone. Nel passaggio da uno schermo all’altro <span class="badge no">non devono</span> scomparire contenuti o funzioni essenziali. Il testo resta ridimensionabile, i contenuti si riordinano correttamente e l’interfaccia funziona in entrambi gli orientamenti dello schermo.</p>
<h2>Servizi e fonti</h2>
<p>Le informazioni seguono standard aperti e vocabolari condivisi. Per i servizi pubblici il riferimento è il profilo CPSV-AP_IT.</p>
<p>Se un dato vive già in una fonte regionale, si integra quella fonte. Vale in particolare per:</p>
<ul>
  <li>il catalogo servizi dell’Accesso Unico;</li>
  <li>banche dati e piattaforme regionali;</li>
  <li>sistemi documentali;</li>
  <li>ricerche che interrogano più sistemi.</li>
</ul>
<p>Integrare non sposta la titolarità del dato: resta a chi è competente. Una ricerca su più fonti deve far capire che tipo di contenuto è uscito, e portare alla fonte giusta.</p>
<p>I siti <span class="badge deve">devono</span> restare coerenti con i servizi disponibili nell’Accesso Unico. Il modello di integrazione tra Accesso Unico e sito istituzionale è il riferimento anche per gli altri siti.</p>
"""

IDENTITA = r"""
<h1>Identità e header</h1>
<p class="lead">L’identità visiva deve rendere subito riconoscibile il sito e l’ente che lo gestisce.</p>
<h2>Colori</h2>
<p><span class="badge dovrebbe">Dovrebbe</span> usare la palette regionale. Un’altra palette, se serve all’identità del soggetto, va motivata e valutata dall’Ufficio dell’RTD. Contrasto e riconoscibilità dei segni istituzionali restano obbligatori comunque.</p>
<ul class="swatches">
  <li><span class="swatch" style="background:#007A52"></span><div><strong>#007A52</strong><small>Primario. Contrasto 5,38:1 sul bianco.</small></div></li>
  <li><span class="swatch" style="background:#00402B"></span><div><strong>#00402B</strong><small>Verde della barra «Regione Umbria». Contrasto 11,88:1 sul bianco.</small></div></li>
  <li><span class="swatch" style="background:#1A1A1A"></span><div><strong>#1A1A1A</strong><small>Testo. Contrasto 17,40:1 sul bianco.</small></div></li>
  <li><span class="swatch" style="background:#2F475E"></span><div><strong>#2F475E</strong><small>Testo e interfaccia. Contrasto 9,62:1 sul bianco.</small></div></li>
</ul>
<p>#007A52 è il colore primario. #00402B è il verde della barra di appartenenza al sistema regionale. #1A1A1A, #2F475E e il bianco servono a testi e interfaccia. La palette non esaurisce i colori: stati, errori, avvisi e dati <span class="badge dovrebbe">dovrebbero</span> seguire i fondamenti del design system .italia.</p>
<p>Il colore <span class="badge no">non deve</span> essere l’unico modo per capire un’informazione, uno stato o un elemento cliccabile. Ogni accoppiata di colori usata davvero <span class="badge deve">deve</span> rispettare i contrasti WCAG 1.4.3 e 1.4.11. Non basta che il singolo colore, da solo sul bianco, «sembri» a posto.</p>
<h2>Carattere</h2>
<p><span class="badge deve">Deve</span> essere Titillium Web per i siti e per i servizi usati via web. Scala, pesi e interlinee <span class="badge dovrebbe">dovrebbero</span> seguire il design system .italia.</p>
<p>Un altro carattere è ammesso per contenuti specialistici, tabelle dense o come fallback, senza peggiorare leggibilità e accessibilità. Il testo <span class="badge deve">deve</span> potersi ingrandire.</p>
<h2>Marchio</h2>
<p>In testata c’è l’identità di chi è titolare del sito. Il marchio della Regione non sostituisce quello degli altri soggetti, salvo il co-branding e la barra «Regione Umbria».</p>
<p>Lo stemma e il marchio della Regione seguono la legge regionale 5/2004 e il manuale d’uso (DGR 1028/2005): proporzioni, colori, niente effetti, rotazioni o deformazioni. L’uso del file del logo è autorizzato dal Servizio Affari generali della Presidenza. Dentro l’header dei siti, per accessibilità e contrasto, prevalgono le regole scritte qui sotto.</p>
<p>Gli altri soggetti usano il proprio marchio, senza deformarlo. Se i colori ufficiali non si leggono sull’header, <span class="badge deve">deve</span> usarsi una variante ufficiale leggibile, anche monocromatica o in negativo, senza cambiare le regole del marchio fuori dal digitale.</p>
<h2>Header</h2>
<p>L’header segue il componente Header di Designers Italia. Al centro, da sinistra:</p>
<ul>
  <li>il segno del soggetto, o del gruppo se c’è un’identità comune;</li>
  <li>il nome del soggetto, in testo oppure nel marchio grafico;</li>
  <li>un sottotitolo facoltativo, che dice che tipo di soggetto è.</li>
</ul>
<p>Si può usare solo il marchio grafico, senza ripetere il nome a fianco, se il soggetto resta chiaro e accessibile.</p>
<div class="mock" aria-hidden="true">
  <div class="slim">Regione Umbria</div>
  <div class="bar">
    <span class="mark"></span>
    <div class="who">Nome dell’ente<small>Sottotitolo</small></div>
  </div>
  <div class="menu"><span>Amministrazione</span><span>Novità</span><span>Servizi</span><span>Documenti e dati</span><span>Argomenti</span></div>
</div>
<p>Lo schema mostra solo l’ordine degli elementi: non è un layout da riprodurre alla lettera.</p>
<p>Il nome <span class="badge deve">deve</span> essere disponibile anche per chi usa una tecnologia assistiva:</p>
<ul>
  <li>alternativa testuale con il nome del soggetto;</li>
  <li>nome ancora disponibile se l’immagine non si carica;</li>
  <li>marchio leggibile da ingrandito e da telefono;</li>
  <li>se il marchio è un link, il nome accessibile dice dove porta;</li>
  <li>se accanto al marchio c’è già il nome in testo, l’alternativa non va ripetuta.</li>
</ul>
<p>Nei siti dei soggetti destinatari, la barra compatta in alto <span class="badge deve">deve</span> dire «Regione Umbria» e linkare il sito istituzionale regionale. È il modello Prossima. Su un portale operativo un pezzo di header può non servire: si omette solo se in quel contesto non c’entra.</p>
<h3>Contrasto dell’header</h3>
<ul>
  <li>Il nome in testo, se non è parte di un logotipo, e gli altri testi dell’header <span class="badge deve">devono</span> avere contrasto almeno 4,5:1 (3:1 se il testo è grande).</li>
  <li>Il segno <span class="badge deve">deve</span> essere leggibile sullo sfondo, anche in versione chiara su fondo scuro. I logotipi hanno l’eccezione WCAG, ma la leggibilità regionale resta.</li>
  <li>Su fondo #007A52, o su un altro fondo scuro della palette, testi e segno si verificano sull’accoppiata reale.</li>
  <li>Su fondo chiaro, stesso controllo.</li>
  <li>Il controllo si fa sul sito implementato, non «perché si usa Bootstrap Italia».</li>
</ul>
<p>Capire chi è il titolare <span class="badge no">non deve</span> dipendere solo dal colore o dalla vista del marchio.</p>
<h2>Identità di gruppo</h2>
<p>Se il soggetto appartiene a un ecosistema con un marchio di gruppo (per esempio le aziende sanitarie in «Umbria in salute»), l’ordine nell’header è:</p>
<ol>
  <li>a sinistra, il segno del gruppo;</li>
  <li>poi il nome dell’ente, in testo o nel suo marchio, ed eventualmente il sottotitolo;</li>
  <li>il marchio proprio dell’ente si può affiancare, se non è già stato usato al posto del nome.</li>
</ol>
<p>Il marchio dell’ente <span class="badge no">non può</span> prendere il posto del segno di gruppo. Può comparire anche in altre zone della homepage, per esempio nell’apertura, purché resti distinguibile dal marchio della Regione.</p>
<p>La barra «Regione Umbria» resta, e non assorbe né l’ente né il gruppo.</p>
<h2>Esempi</h2>
<p>Homepage già online ed esempi teorici sono raccolti in <a href="esempi/index.html">Esempi di siti</a>. Nessuno di questi fissa la composizione della pagina: restano il filo comune di palette, carattere, card e barra «Regione Umbria».</p>
"""

ESEMPI = r"""
<h1>Esempi di siti</h1>
<p class="lead">Alcuni siti mostrano il modello già in uso. Altri sono esempi teorici di homepage: cambiano marchio, nome e, se serve, le voci di menu. Non fissano un layout unico.</p>
<p>In tutti restano palette, carattere, card e barra «Regione Umbria», secondo il livello di ciascuna regola.</p>

<h2>Già online</h2>
<p>Sono siti del sistema regionale. L’immagine è un riferimento descrittivo: il sito vero può essere cambiato dopo.</p>
<div class="examples">
<figure class="example">
  <img src="../../img/esempi/insalute.jpg" alt="Homepage di Umbria in Salute, portale dei servizi sanitari.">
  <figcaption>Portale dei servizi sanitari per cittadini e operatori. <a href="https://insalute.regione.umbria.it/">insalute.regione.umbria.it</a></figcaption>
</figure>

<figure class="example">
  <img src="../../img/esempi/accesso-unico.jpg" alt="Homepage di Umbria Accesso Unico, catalogo dei servizi.">
  <figcaption>Catalogo dei servizi regionali. <a href="https://accessounico.regione.umbria.it/">accessounico.regione.umbria.it</a></figcaption>
</figure>

<figure class="example">
  <img src="../../img/esempi/cup.jpg" alt="Homepage del CUP Umbria, prenotazioni sanitarie.">
  <figcaption>Portale operativo per prenotare visite ed esami. <a href="https://cup.regione.umbria.it/">cup.regione.umbria.it</a></figcaption>
</figure>
</div>

<h2>Esempi teorici</h2>
<p>Servono a vedere come lo stesso modello si adatta a soggetti diversi. I dati e i testi nelle figure sono di esempio.</p>
<div class="examples">
<figure class="example">
  <img src="../../img/esempi/agenzia.jpg" alt="Esempio teorico di homepage di un’agenzia regionale, Arpa Umbria.">
  <figcaption>Agenzia regionale. Menu adattato alle funzioni dell’ente, con ricerca in evidenza.</figcaption>
</figure>

<figure class="example">
  <img src="../../img/esempi/sanitaria.jpg" alt="Esempio teorico di homepage di un’azienda sanitaria, USL Umbria 2.">
  <figcaption>Azienda sanitaria, con il marchio di gruppo Umbria in salute e l’accesso ai servizi del territorio.</figcaption>
</figure>

<figure class="example">
  <img src="../../img/esempi/partecipata.jpg" alt="Esempio teorico di homepage di una società partecipata, Sviluppumbria.">
  <figcaption>Società partecipata. In evidenza bandi, novità e i destinatari del sito.</figcaption>
</figure>

<figure class="example">
  <img src="../../img/esempi/tematico.jpg" alt="Esempio teorico di homepage di un sito tematico, Punto Digitale Facile.">
  <figcaption>Sito tematico, dedicato a una sola iniziativa. Il menu segue i contenuti di quel canale.</figcaption>
</figure>

<figure class="example">
  <img src="../../img/esempi/portale.jpg" alt="Esempio teorico di homepage di un portale di servizio, CURIT Umbria.">
  <figcaption>Portale di servizio, con lo sportello online tra le voci principali.</figcaption>
</figure>
</div>
"""

NAVIGAZIONE = r"""
<h1>Pagine e menu</h1>
<p class="lead">Il menu aiuta le persone a trovare ciò che cercano. Può cambiare in base al sito, mentre schede e card seguono sempre le regole comuni.</p>
<h2>Cinque voci</h2>
<p>Per i siti istituzionali il menu principale <span class="badge dovrebbe">dovrebbe</span> essere:</p>
<ol>
  <li><strong>Amministrazione</strong> — strutture, organi, responsabili, atti di organizzazione, contatti, trasparenza. È l’accesso alla governance del soggetto.</li>
  <li><strong>Novità</strong> — notizie, comunicati, eventi e altri aggiornamenti.</li>
  <li><strong>Servizi</strong> — servizi a cittadini, imprese e altre amministrazioni. Se la scheda è nel catalogo dell’<a href="../../accesso-unico/index.html">Accesso Unico</a>, si rimanda lì.</li>
  <li><strong>Documenti e dati</strong> — documenti pubblici e, se ci sono, dati, cercabili per tipo e per argomento.</li>
  <li><strong>Argomenti</strong> — i temi del soggetto. I Focus, se ci sono, raccolgono programmi trasversali.</li>
</ol>
<p>Nei siti tematici e nei portali di servizio, il menu può adattarsi alle funzioni offerte. Le sezioni e le tipologie del modello regionale devono però restare riconoscibili.</p>
<p>Si <span class="badge puo">possono</span> aggiungere voci o eliminare quelle non pertinenti. Un ente specialistico, per esempio, può rinunciare ad «Argomenti» o aggiungere una voce dedicata alle proprie funzioni. Se non ha un catalogo dei servizi, rimanda ad Accesso Unico.</p>
<p>Lo scostamento <span class="badge no">non può</span> toccare identità, card, tipologie, accessibilità e reperibilità.</p>
<p>Il menu <span class="badge no">non deve</span> copiare l’organigramma interno. Si parte da cosa le persone cercano e da cosa devono fare.</p>
<h2>Argomenti e Focus</h2>
<p>Gli argomenti servono a classificare i contenuti. I Focus raccolgono invece iniziative o programmi che attraversano più temi. Il loro uso è <span class="badge dovrebbe">consigliato</span>. Un ente piccolo <span class="badge puo">può</span> adottare una classificazione più semplice, mantenendo le tipologie e le card previste.</p>
<p>La pagina di un argomento presenta il tema e mostra solo le sezioni che contengono informazioni: novità, documenti, servizi, progetti, organizzazione, siti ed enti collegati, bandi. Le sezioni vuote non compaiono e le card restano le stesse usate nel resto del sito.</p>
<p>I campi delle card di argomento e focus sono nella <a href="../schede/index.html#argomenti">libreria schede</a>.</p>
<h2>Homepage</h2>
<p>La homepage orienta, ma non è l’unico punto di ingresso: molte persone arrivano da un motore di ricerca, da un link o da una pagina interna. Non esiste quindi un modello unico. La composizione dipende dalla funzione del sito e può cambiare nel tempo.</p>
<p>Di solito contiene il menu, la ricerca e una selezione di notizie, eventi, campagne, temi o servizi. La scelta dipende dai bisogni delle persone, dagli obblighi di pubblicazione e dai dati di utilizzo. Restano sempre valide le regole su identità, tipologie, card e accessibilità.</p>
<h2>Ricerca in evidenza</h2>
<p>La homepage <span class="badge puo">può</span> mettere in primo piano un campo di ricerca, con un’immagine o con una forma grafica coerente con l’identità. La ricerca è la funzione: si usa anche senza l’immagine. Immagine e animazioni <span class="badge no">non devono</span> spostare il campo, coprire il testo o ignorare chi preferisce meno movimento.</p>
<p>I risultati di una ricerca su più fonti indicano il tipo di contenuto e portano alla fonte. I suggerimenti, se ci sono, restano accessibili e coerenti con le tipologie.</p>
<h2>Dentro ogni scheda</h2>
<p>Oltre ai campi della singola tipologia, una scheda di dettaglio ha, quando servono: titolo, descrizione breve, breadcrumb, indice delle sezioni presenti, etichette di argomento, data di ultimo aggiornamento, «A cura di». Si possono aggiungere condivisione, stampa, lettura vocale e invio.</p>
<p>I link devono far capire dove portano ed essere usabili. Al posto delle card si possono usare elenchi, tabelle o mappe, se per quel contenuto si capisce meglio così.</p>
"""

SCHEDE = r"""
<h1>Schede e card</h1>
<p class="lead">Ogni tipo di contenuto ha una scheda completa e una card sintetica, usata negli elenchi e nelle pagine di raccolta.</p>
<p>Quando un campo è pertinente, <span class="badge deve">devono</span> restare invariati il suo significato, la sua importanza e la sua presenza nella scheda o nella card. I campi non pertinenti non si mostrano. Nel database possono avere nomi tecnici diversi: ciò che conta è il significato.</p>
<p>Le card dello stesso tipo, nello stesso sito, <span class="badge deve">devono</span> somigliarsi. Lo stile Bootstrap Italia <span class="badge dovrebbe">dovrebbe</span> essere quello di riferimento. Altre tipologie non elencate qui, compresi i dataset, seguono i modelli nazionali.</p>
<p>Il markup usato sul sito Prossima, con header, menu e card già montati, è nella pagina <a href="../../kit/index.html">Componenti</a>.</p>
<p>Tutte le schede includono, quando servono, titolo, descrizione breve, breadcrumb, indice, argomenti, data di aggiornamento e indicazione «A cura di».</p>
<nav class="toc" aria-label="Tipologie">
  <a href="#novita">Novità</a>
  <a href="#evento">Evento</a>
  <a href="#servizio">Servizio</a>
  <a href="#documento">Documento</a>
  <a href="#progetto">Progetto</a>
  <a href="#bando">Bando</a>
  <a href="#unita">Unità organizzativa</a>
  <a href="#persona">Persona</a>
  <a href="#luogo">Luogo</a>
  <a href="#argomenti">Argomenti e Focus</a>
</nav>

<section class="sheet" id="novita">
  <h2>Novità <span class="badge deve">Deve</span></h2>
  <p>Notizie, comunicati stampa e avvisi.</p>
  <article class="sample-card">
    <p class="kicker">Comunicato · 12 marzo 2026</p>
    <h3>Titolo della notizia</h3>
    <p>Sintesi in poche righe, abbastanza da capire se aprire la scheda.</p>
    <p class="more">Leggi tutto</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>etichetta di tipologia o di argomento;</li>
    <li>data;</li>
    <li>titolo;</li>
    <li>sintesi;</li>
    <li>collegamento «Leggi tutto»;</li>
    <li>immagine in evidenza, se c’è.</li>
  </ul>
  <h3>Nella scheda</h3>
  <p>Tipologia, titolo, descrizione breve, corpo, data, tempo di lettura se calcolato, immagine, media e video, documenti collegati (sono schede a parte), allegati caricati sulla scheda, dataset, luoghi, argomenti, strutture e persone «A cura di», data di aggiornamento. Numero di comunicato e scadenza degli avvisi si mostrano se sono valorizzati.</p>
</section>

<section class="sheet" id="evento">
  <h2>Evento <span class="badge deve">Deve</span></h2>
  <p>Un’iniziativa con una data e, di solito, un luogo.</p>
  <article class="sample-card">
    <p class="kicker">12–14 aprile 2026</p>
    <h3>Titolo dell’evento</h3>
    <p>Sintesi: a chi è rivolto e cosa succede.</p>
    <p class="more">Vai all’evento</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>titolo;</li>
    <li>intervallo di date;</li>
    <li>sintesi;</li>
    <li>immagine, se c’è;</li>
    <li>collegamento.</li>
  </ul>
  <h3>Nella scheda</h3>
  <p>Titolo, descrizione breve, «Cos’è», date e orari di inizio e fine (con aggiunta al calendario se prevista), destinatari, luogo anche con mappa, costi, allegati, contatti, appuntamenti correlati, progetti collegati, patrocinio e sponsor, argomenti, immagine, data di aggiornamento.</p>
  <p>Gli allegati sono file di supporto all’iniziativa. La distinzione tra annessi e allegati vale per i documenti, non per gli eventi.</p>
</section>

<section class="sheet" id="servizio">
  <h2>Servizio <span class="badge deve">Deve</span></h2>
  <p>La scheda con cui una persona capisce un servizio pubblico. Se il servizio è già nel catalogo dell’<a href="../../accesso-unico/index.html">Accesso Unico</a>, si prende da lì o si rimanda a quella scheda, senza gestire due volte le stesse informazioni. Come si pubblica sul portale o in app è nelle sezioni Accesso Unico e UmbriaFacile.</p>
  <article class="sample-card">
    <p class="kicker">Ambiente</p>
    <h3>Chiedere un’autorizzazione</h3>
    <p>Sintesi di cosa permette di fare il servizio.</p>
    <p class="more">Accedi al servizio</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>etichetta di argomento o materia;</li>
    <li>titolo, meglio con un verbo all’infinito;</li>
    <li>sintesi;</li>
    <li>collegamento alla scheda oppure all’azione per usare il servizio. Il testo del link dice dove porta davvero.</li>
  </ul>
  <h3>Nella scheda</h3>
  <ul>
    <li>titolo e descrizione sintetica;</li>
    <li>«Che cos’è»;</li>
    <li>«A chi si rivolge» e requisiti;</li>
    <li>«Come accedere»: autenticazione, moduli, canali;</li>
    <li>«Che cosa serve»;</li>
    <li>costi e vincoli;</li>
    <li>«Cosa si ottiene»;</li>
    <li>fasi, tempi e scadenze;</li>
    <li>controlli, contatti, documenti e allegati;</li>
    <li>servizi collegati, materie e argomenti;</li>
    <li>il collegamento alla procedura online, come azione distinta dalla parte informativa;</li>
    <li>data di aggiornamento.</li>
  </ul>
  <p>Questi campi descrivono l’interfaccia. Non sono un secondo censimento dei servizi, accanto alle regole dell’Accesso Unico.</p>
</section>

<section class="sheet" id="documento">
  <h2>Documento pubblico <span class="badge deve">Deve</span></h2>
  <p>Atti e materiali da consultare.</p>
  <article class="sample-card">
    <p class="kicker">Delibera</p>
    <h3>Titolo del documento</h3>
    <p>Sintesi di che atto è e cosa contiene.</p>
    <p class="more">Leggi tutto</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>etichetta di tipologia;</li>
    <li>icona di documento;</li>
    <li>titolo;</li>
    <li>sintesi;</li>
    <li>collegamento «Leggi tutto».</li>
  </ul>
  <h3>Nella scheda</h3>
  <p>Titolo, descrizione breve e estesa, tipo di documento, numero e data di protocollo se servono, unità responsabile, argomenti e focus, date di creazione e di validità o pubblicazione, file principale (formato, dimensione, licenza), annessi e allegati distinti per funzione, autori, norme, documenti collegati, servizi e dataset collegati, data di aggiornamento.</p>
  <p>Chi legge <span class="badge deve">deve</span> capire che cosa è il documento principale e che relazione hanno i file associati.</p>
</section>

<section class="sheet" id="progetto">
  <h2>Progetto <span class="badge deve">Deve</span></h2>
  <p>Iniziative, programmazione e risorse.</p>
  <article class="sample-card">
    <p class="kicker">In corso</p>
    <h3>Titolo del progetto</h3>
    <p>Sintesi di obiettivo e periodo.</p>
    <p class="more">Vai al progetto</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>titolo;</li>
    <li>sintesi;</li>
    <li>stato, se è previsto;</li>
    <li>collegamento.</li>
  </ul>
  <h3>Nella scheda</h3>
  <p>Titolo, sottotitolo, descrizione, date di inizio e fine, obiettivi, risultati, programmazione e fonti di finanziamento, budget, attori (titolare, capofila, attuatore) con la card dell’unità organizzativa, documenti, allegati, codici del progetto compreso il CUP se c’è, stato, argomenti e focus, data di aggiornamento.</p>
</section>

<section class="sheet" id="bando">
  <h2>Bando <span class="badge deve">Deve</span></h2>
  <p>Una procedura di evidenza pubblica. I campi si usano in base al tipo di procedura e agli obblighi di pubblicazione, trasparenza e privacy. Quelli che servono a classificare, filtrare e ordinare <span class="badge deve">devono</span> essere dati strutturati e, se esistono, vocabolari controllati.</p>
  <article class="sample-card">
    <p class="kicker">Aperto · scade il 30 giugno 2026</p>
    <h3>Titolo del bando</h3>
    <p>Sintesi di chi può partecipare e per cosa.</p>
    <p class="more">Vai al bando</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>titolo;</li>
    <li>date rilevanti;</li>
    <li>stato, se è mostrato;</li>
    <li>sintesi;</li>
    <li>collegamento.</li>
  </ul>
  <h3>Nella scheda</h3>
  <p>Identificativo, titolo, descrizione, tipo di bando, ente, materia, argomenti, stato, data di pubblicazione, apertura e chiusura delle domande, destinatari, territorio, requisiti, come si accede, cosa serve, cosa si ottiene, costi, criteri di selezione, fasi, fonte e dotazione finanziaria, struttura e contatti, procedimento collegato, norme, atti e pubblicazioni compreso il BUR, moduli e allegati, chiarimenti e proroghe, esiti e graduatorie, data di aggiornamento, link alle piattaforme ufficiali.</p>
  <p>Finché non c’è il collegamento alla fonte dati, si può rimandare alla piattaforma che pubblica i bandi. Sulla parte visibile nel sito restano identità, card, accessibilità e contrasto. Se la scheda è sul sito, informazioni e aggiornamento <span class="badge deve">devono</span> restare allineati alla fonte, e gli atti ufficiali devono essere consultabili.</p>
</section>

<section class="sheet" id="unita">
  <h2>Unità organizzativa <span class="badge deve">Deve</span></h2>
  <p>Una struttura dell’ente: direzione, servizio, ufficio.</p>
  <article class="sample-card">
    <p class="kicker">Servizio</p>
    <h3>Nome della struttura</h3>
    <p class="more">Leggi tutto</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>etichetta del tipo (Direzione, Servizio, altro);</li>
    <li>denominazione;</li>
    <li>«Leggi tutto».</li>
  </ul>
  <h3>Nella scheda</h3>
  <p>Denominazione, tipologia, argomenti, competenze, sedi e contatti (collegate al luogo, se è censito), responsabile con la card della persona, strutture sopra e sotto. L’organigramma di trasparenza resta nella sezione prevista dal decreto legislativo 33/2013.</p>
</section>

<section class="sheet" id="persona">
  <h2>Persona pubblica <span class="badge deve">Deve</span></h2>
  <p>Una persona con un incarico pubblico.</p>
  <article class="sample-card">
    <p class="kicker">Direttrice</p>
    <h3>Nome e cognome</h3>
    <p class="more">Vai alla scheda</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>nominativo;</li>
    <li>ruolo o struttura;</li>
    <li>collegamento.</li>
  </ul>
  <h3>Nella scheda</h3>
  <p>Nominativo, contatti istituzionali, strutture di cui è responsabile. Le voci di trasparenza si mostrano solo se sono valorizzate e pubblicabili.</p>
</section>

<section class="sheet" id="luogo">
  <h2>Luogo <span class="badge deve">Deve</span></h2>
  <p>Una sede o un punto di interesse.</p>
  <article class="sample-card">
    <p class="kicker">Sede</p>
    <h3>Nome del luogo</h3>
    <p>Via, numero, città.</p>
    <p class="more">Vai al luogo</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>denominazione;</li>
    <li>indirizzo;</li>
    <li>collegamento.</li>
  </ul>
  <h3>Nella scheda</h3>
  <p>Nome e nome alternativo, indirizzo e CAP, coordinate, descrizione breve e estesa, orari, accessibilità del luogo, contatti, servizi presenti, luoghi collegati.</p>
</section>

<section class="sheet" id="argomenti">
  <h2>Argomento e Focus <span class="badge dovrebbe">Dovrebbe</span></h2>
  <p>Servono a raggruppare contenuti diversi senza copiarli. Se si usano, card e struttura <span class="badge deve">devono</span> seguire queste regole. L’elenco degli argomenti del sito della Regione non è un elenco obbligatorio per gli altri soggetti.</p>
  <article class="sample-card">
    <p class="kicker">Argomento</p>
    <h3>Nome del tema</h3>
  </article>
  <article class="sample-card">
    <p class="kicker">Focus</p>
    <h3>Titolo del focus</h3>
    <p>Sintesi del programma o dell’iniziativa.</p>
    <p class="more">Leggi tutto</p>
  </article>
  <h3>Nella card</h3>
  <ul>
    <li>Argomento: icona e nome.</li>
    <li>Focus: immagine o icona, titolo, sintesi, «Leggi tutto».</li>
  </ul>
  <p>Come si compone la pagina di un argomento è descritto in <a href="../navigazione/index.html">Pagine e menu</a>.</p>
</section>
"""

CONFORMITA = r"""
<h1>Verifica e nulla osta</h1>
<p class="lead">Prima di pubblicare un sito nuovo o un rifacimento sostanziale, occorre ottenere il nulla osta dell’Ufficio dell’RTD.</p>
<h2>Chi tiene il modello</h2>
<div class="table-wrap">
<table>
  <thead><tr><th>Chi</th><th>Compito</th></tr></thead>
  <tbody>
    <tr><td>Direzione competente sull’Agenda digitale</td><td>Indirizzo e coordinamento delle politiche su siti e servizi.</td></tr>
    <tr><td>Servizio governo dei dati, open data, accesso unico, semplificazione e facilitazione digitale</td><td>Coordinamento tecnico del modello, esperienza d’uso, architettura dell’informazione, specifiche comuni, coerenza con l’Accesso Unico, tipologie di contenuto.</td></tr>
    <tr><td>Ufficio dell’RTD</td><td>Verifica di conformità e nulla osta.</td></tr>
    <tr><td>Servizio comunicazione istituzionale</td><td>Contenuti e chiarezza del sito istituzionale della Regione. Autorizza l’uso del marchio regionale, insieme alle regole dell’header.</td></tr>
    <tr><td>Soggetto titolare del sito</td><td>Applica le regole sui propri siti, li mantiene conformi, li integra con l’Accesso Unico quando previsto.</td></tr>
    <tr><td>RTD del soggetto, o un referente</td><td>Coordina l’attuazione e invia la scheda di verifica.</td></tr>
    <tr><td>Redazione e referenti web</td><td>Contenuti, tipologie, classificazioni, aggiornamento, accessibilità dei testi.</td></tr>
  </tbody>
</table>
</div>
<p>Il titolare resta responsabile anche quando affida il lavoro a un fornitore. Chi progetta o sviluppa il sito deve quindi rispettare le stesse regole di design.</p>
<p>Il nulla osta verifica soltanto la conformità del design. Non sostituisce i controlli su privacy, sicurezza e trasparenza, né quelli previsti per <a href="../../umbria-facile/index.html">UmbriaFacile</a> e <a href="../../accesso-unico/index.html">Accesso Unico</a>.</p>
<h2>Quando si chiede</h2>
<ul>
  <li>prima di pubblicare un sito nuovo;</li>
  <li>dopo un aggiornamento sostanziale, come il cambio di template, il restyling di header, menu o homepage oppure un intervento strutturale su interfaccia, piattaforma, architettura o identità;</li>
  <li>quando si sostituisce un sito. Durante la dismissione o la migrazione restano validi gli obblighi di conservazione.</li>
</ul>
<p>La manutenzione ordinaria, se non modifica identità, card o tipologie, non richiede né la scheda né il nulla osta. Gli elementi obbligatori devono comunque restare conformi.</p>
<p>Per un servizio che entra in app o nell’Accesso Unico, il controllo di design avviene nel collaudo di quel canale. Una scheda di verifica a parte non serve se l’interfaccia non cambia in modo sostanziale rispetto a un modello già verificato. Si guardano interfaccia, identità, card, tipologie, accessibilità, usabilità e, se c’entra, interoperabilità.</p>
<h2>Come funziona</h2>
<ol class="steps">
  <li>
    <h3>Verifica interna</h3>
    <p>L’RTD o il referente del soggetto controlla il sito e compila la scheda.</p>
  </li>
  <li>
    <h3>Invio</h3>
    <p>La scheda arriva all’Ufficio dell’RTD, con l’ambiente da verificare.</p>
  </li>
  <li>
    <h3>Esito</h3>
    <p>L’Ufficio può chiedere integrazioni, rilasciare il nulla osta o negarlo. Senza nulla osta non si va in esercizio. Un obbligo applicabile e non rispettato blocca il rilascio, salvo i passaggi transitori previsti. Le voci segnate «non pertinente» vanno motivate.</p>
  </li>
</ol>
<h2>Cosa contiene la scheda</h2>
<p>La prima parte identifica il progetto: soggetto, nome e tipo di sito, URL definitivo e di prova, referente, struttura responsabile e data prevista di pubblicazione.</p>
<p>Va poi indicato il tipo di intervento: nuovo sito, aggiornamento sostanziale, sostituzione o manutenzione ordinaria.</p>
<p>La checklist si compila scegliendo «Sì», «No» o «Non pertinente» per ogni voce.</p>
<h3>Obblighi</h3>
<ul>
  <li>contrasti WCAG 2.1 A e AA;</li>
  <li>Titillium Web per i testi di interfaccia;</li>
  <li>card delle tipologie pertinenti, con i campi e con uno stile coerente nel sito;</li>
  <li>tipologie di contenuto allineate al modello;</li>
  <li>header: segno a sinistra e nome accessibile, in testo o nel marchio;</li>
  <li>marchi leggibili;</li>
  <li>marchio proprio del titolare;</li>
  <li>accessibilità: dichiarazione, verifica, linee guida AgID e WCAG 2.1 AA;</li>
  <li>coerenza con l’Accesso Unico e con i cataloghi regionali, se il sito espone servizi;</li>
  <li>scambio dati secondo le specifiche regionali, quando l’integrazione è un obbligo.</li>
</ul>
<h3>Raccomandazioni, da dichiarare comunque</h3>
<ul>
  <li>menu a cinque voci, con le eccezioni ammesse;</li>
  <li>argomenti e focus, se pertinenti;</li>
  <li>servizi descritti con CPSV-AP_IT;</li>
  <li>palette regionale, oppure la motivazione di una palette diversa.</li>
</ul>
<h3>Cosa si allega</h3>
<ul>
  <li>indirizzo dell’ambiente di verifica;</li>
  <li>dichiarazione di accessibilità, anche in bozza, e esito della verifica;</li>
  <li>screenshot dell’header su desktop e su telefono;</li>
  <li>screenshot dell’esperienza d’uso.</li>
</ul>
<p>Firma l’RTD o il referente del soggetto. L’istruttoria (protocollo, esito, prescrizioni) è compilata dall’Ufficio dell’RTD.</p>
<h2>Siti già online</h2>
<p>Un sito nuovo deve essere conforme fin dalla pubblicazione. I siti esistenti si adeguano in occasione di un intervento di razionalizzazione, di un aggiornamento sostanziale, di un rifacimento o di una sostituzione. Gli obblighi previsti direttamente dalla legge, invece, si applicano subito.</p>
<h2>In un affidamento</h2>
<p>Le regole valgono anche per chi progetta, sviluppa o aggiorna il sito su incarico. Il committente le inserisce nel capitolato o nel contratto; il fornitore applica la versione in vigore al momento del bando o dell’affidamento.</p>
<p>In sintesi il fornitore garantisce: contrasti, Titillium Web, header e barra «Regione Umbria», tipologie e card, responsive, dominio <code>*.regione.umbria.it</code> per i siti nuovi (salvo diversa indicazione motivata), coerenza con i servizi regionali, accessibilità WCAG 2.1 A e AA verificata sul sito vero.</p>
<p>Il fornitore può scegliere gli strumenti di sviluppo: il tema WordPress regionale resta facoltativo. Salvo accordi scritti diversi, il committente continua a gestire i contenuti editoriali, la dichiarazione di accessibilità e le segnalazioni degli utenti.</p>
<p>A collaudo si consegna la documentazione (interfaccia, elenco tipologie, report di accessibilità, manuali, codice e asset) e si collabora alla scheda di verifica. La messa in esercizio, quando il nulla osta è richiesto, avviene solo dopo il rilascio. Le difformità si correggono a cura del fornitore. Sono difformità rilevanti: omettere un obbligo, togliere campi obbligatori, mancare l’accessibilità dichiarata.</p>
<p>Un subappalto non alleggerisce questi obblighi. Un aggiornamento successivo delle regole non riscrive da solo i contratti già firmati, ferma la legge e ferma la manutenzione pluriennale, dove l’adeguamento si può prevedere.</p>
<p>Formula utile nel contratto: la conformità agli elementi obbligatori di design è requisito di accettazione della prestazione.</p>
<p>Le modifiche agli obblighi si adottano con lo stesso atto che approva le regole.</p>
"""

PAGES = [
    ("index.html", "home", "Introduzione", HOME),
    ("umbria-facile/index.html", "uf", "UmbriaFacile", UF),
    ("accesso-unico/index.html", "au", "Accesso Unico", AU),
    ("design/index.html", "regole", "Regole di design", REGOLE),
    ("design/identita/index.html", "identita", "Identità e header", IDENTITA),
    ("design/esempi/index.html", "esempi", "Esempi di siti", ESEMPI),
    ("design/navigazione/index.html", "pagine", "Pagine e menu", NAVIGAZIONE),
    ("design/schede/index.html", "schede", "Schede e card", SCHEDE),
    ("kit/index.html", "kit", "Componenti", overview()),
    ("design/conformita/index.html", "verifica", "Verifica e nulla osta", CONFORMITA),
]
for _gid, _title, _lead, _items in GROUPS:
    PAGES.append((f"kit/{_gid}/index.html", f"kit-{_gid}", _title, group_body(_gid, "../anteprime")))

if __name__ == "__main__":
    for rel, key, title, body in PAGES:
        page(rel, key, title, body)

# -*- coding: utf-8 -*-
"""Generate the static pages. Run from anywhere: python scripts/build_site.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "docs"

NAV = [
    ("group", "Guide"),
    ("home", "Introduzione", "index.html"),
    ("uf", "UmbriaFacile", "umbria-facile/index.html"),
    ("au", "Accesso Unico", "accesso-unico/index.html"),
    ("group", "Design"),
    ("regole", "Regole", "design/index.html"),
    ("identita", "Identità e header", "design/identita/index.html"),
    ("pagine", "Pagine e menu", "design/navigazione/index.html"),
    ("schede", "Schede e card", "design/schede/index.html"),
    ("verifica", "Verifica e nulla osta", "design/conformita/index.html"),
]


def href(from_rel, to_rel):
    start = Path(from_rel).parent
    return Path(__import__("os").path.relpath(to_rel, start)).as_posix()


def nav_html(from_rel, current):
    parts = ["<nav>"]
    for item in NAV:
        if item[0] == "group":
            parts.append(f'<p class="group">{item[1]}</p>')
            continue
        key, label, target = item
        current_attr = ' aria-current="page"' if key == current else ""
        cls = ""
        if key not in ("home", "uf", "au"):
            cls = ' class="sub"'
        parts.append(
            f'<div{cls}><a href="{href(from_rel, target)}"{current_attr}>{label}</a></div>'
        )
    parts.append("</nav>")
    return "\n".join(parts)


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
  <title>{title} — Siti e servizi digitali</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Titillium+Web:wght@400;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{css}">
</head>
<body>
  <a class="skip" href="#contenuto">Vai al contenuto</a>
  <header class="top">
    <a class="mark" href="{home}"><img class="regione" src="{logo_regione}" alt="Regione Umbria, Giunta regionale"></a>
    <a class="sitename" href="{home}">Siti e servizi digitali</a>
    <a class="mark" href="{home}"><img class="agenda" src="{logo_agenda}" alt="Agenda digitale dell'Umbria 2030"></a>
  </header>
  <div class="shell">
    <aside class="nav">
      <button class="nav-toggle" type="button" aria-expanded="false">Indice</button>
      {nav_html(rel, key)}
    </aside>
    <main class="content" id="contenuto">
      {body}
      <footer class="colophon">Testo di lavoro, in forma semplificata. Non sostituisce le specifiche quando saranno approvate.</footer>
    </main>
  </div>
  <script>
    var btn = document.querySelector(".nav-toggle");
    var nav = document.querySelector(".nav");
    btn.addEventListener("click", function () {{
      var open = nav.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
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
<p class="lead">Regole semplici per pubblicare un servizio nell’app UmbriaFacile, sul portale Accesso Unico, e per costruire i siti dell’amministrazione regionale.</p>
<div class="banner">Bozza di lavoro. Le pagine accorciano e ordinano i testi, senza cambiarne il senso.</div>
<div class="cards">
  <a class="tile" href="umbria-facile/index.html"><strong>UmbriaFacile</strong><span>Come un servizio entra nell’app, chi lo valuta e chi lo pubblica.</span></a>
  <a class="tile" href="accesso-unico/index.html"><strong>Accesso Unico</strong><span>Come un servizio entra nel portale, tra scheda informativa e modulo.</span></a>
  <a class="tile" href="design/index.html"><strong>Design</strong><span>Cosa è obbligatorio nei siti: identità, menu, schede e card.</span></a>
</div>
<h2>Come sono divise</h2>
<ul>
  <li><a href="umbria-facile/index.html">UmbriaFacile</a> vale per l’app. Dice chi decide, con quali criteri e in quali passi si pubblica.</li>
  <li><a href="accesso-unico/index.html">Accesso Unico</a> vale per il portale dei servizi. Distingue la scheda che spiega il servizio dal punto in cui il cittadino invia la pratica.</li>
  <li><a href="design/index.html">Design</a> vale per i siti e, dove c’entra, per le interfacce dei servizi. Qui ci sono le regole e la libreria di schede e card.</li>
</ul>
<p>Un servizio può comparire in più sezioni. La scheda che lo descrive sta nel <a href="design/schede/index.html#servizio">design</a>. Il modo in cui si pubblica sul portale sta nell’<a href="accesso-unico/index.html">Accesso Unico</a>. Il modo in cui entra in app sta in <a href="umbria-facile/index.html">UmbriaFacile</a>.</p>
<h2>Parole usate nel design</h2>
<p>Nel design ogni regola ha un peso.</p>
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
<p class="lead">UmbriaFacile è l’app della Regione per i servizi a cittadini e imprese. Un servizio nuovo, se va su un’app, entra qui.</p>
<h2>A cosa serve</h2>
<p>L’app riunisce i servizi interattivi in un’unica esperienza, pensata per il telefono, disponibile sempre. Le strutture della Giunta e le altre articolazioni non pubblicano app native proprie per i servizi al cittadino, salvo un motivo tecnico dimostrato. I servizi non rivolti al cittadino si valutano caso per caso.</p>
<h2>A chi si applica</h2>
<p>Alla Regione e all’amministrazione regionale allargata: agenzie, enti strumentali e altri organismi controllati dalla Regione, aziende sanitarie ed enti del servizio sanitario regionale. Restano fuori i siti dedicati solo a cultura e turismo.</p>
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
<p>Valuta i servizi candidati, le priorità, e segue realizzazione, collaudo e pubblicazione. È composto almeno da:</p>
<ul>
  <li>RTD o un delegato, che coordina;</li>
  <li>PuntoZero, tramite il responsabile della commessa;</li>
  <li>un rappresentante della data governance;</li>
  <li>il servizio regionale della sicurezza informatica;</li>
  <li>il DPO della Regione.</li>
</ul>
<p>Il comitato raccoglie le esigenze, ammette i servizi e ne sorveglia il miglioramento una volta online.</p>
<h2>Criteri per entrare in app</h2>
<ul>
  <li><strong>Niente app parallele.</strong> Il servizio al cittadino si integra in UmbriaFacile.</li>
  <li><strong>Bisogno delle persone.</strong> Si parte dai servizi che interessano di più: quanti cittadini tocca, quante richieste arrivano già oggi, quali processi non sono ancora digitali, dove l’esperienza attuale è povera, se l’app è un aiuto vero per quel pubblico, se il servizio ha un rilievo anche nazionale.</li>
  <li><strong>Costi e fattibilità.</strong> Si tengono insieme priorità per chi usa il servizio, complessità, tempi, sistemi di terze parti, costi di realizzazione e di esercizio, lavoro manuale che si riduce.</li>
  <li><strong>Architettura.</strong> Si preferiscono piattaforma, cloud e microservizi, in linea con UmbriaFacile.</li>
  <li><strong>Dati.</strong> Si verifica se i dati ci sono già, se sono di qualità, se esistono API, di chi sono e quali adempimenti servono.</li>
  <li><strong>Sicurezza e interoperabilità.</strong> Si guarda a autenticazione, pagamenti, protocollo, notifiche, back-office, privacy.</li>
  <li><strong>Inclusione.</strong> Il servizio è accessibile e rispetta i diritti digitali.</li>
</ul>
<p>Un’eccezione è possibile solo per un vincolo tecnico di un portale molto complesso, o per cultura e turismo. Va scritta in una relazione tecnica del comitato.</p>
<p>Se i candidati sono molti, si ordina per: cittadini coinvolti, volume d’uso, tempo risparmiato, obblighi di legge, semplicità del processo, quanto è già digitale, costo, integrazioni già disponibili.</p>
<h2>I quattro passi</h2>
<p>Li svolge il comitato. Poi si passa alla realizzazione.</p>
<ol class="steps">
  <li>
    <h3>Conformità</h3>
    <p>Si guardano gli aspetti amministrativi, economici e funzionali: responsabile del procedimento, titolare del dato, finanziamento e budget, sicurezza (per esempio se serve l’autenticazione). Chi propone il servizio presenta una relazione sulla privacy fin dalla progettazione.</p>
  </li>
  <li>
    <h3>Fattibilità tecnica</h3>
    <p>Si verifica come il servizio entra nell’infrastruttura. Se i dati e le API esistono già e bastano, o se serve un livello intermedio. Le API nuove seguono gli standard nazionali e internazionali. Le API già presenti si controllano anche sulla sicurezza richiesta da UmbriaFacile.</p>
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
<p>Prima del pubblico, il servizio si prova in pre-produzione. La struttura verifica che il processo sia giusto. Un referente tecnico del comitato verifica il resto.</p>
<ul>
  <li>L’esperienza d’uso rispetta le linee guida AgID, l’accessibilità, Prossima, il design system .italia, e quanto approvato al passo 3.</li>
  <li>Cybersicurezza e DPO validano protezione e trattamento dei dati.</li>
</ul>
<h2>Pubblicazione</h2>
<p>Dopo l’ok formale del servizio referente, solo PuntoZero integra il servizio nell’app e invia l’aggiornamento ad App Store e Play Store. I tempi di disponibilità dipendono dalla revisione degli store.</p>
<h2>Quando è online</h2>
<p>La struttura owner resta responsabile del servizio, dei dati e dell’ufficio competente. Piattaforma, rete e sicurezza restano a PuntoZero e ai servizi ICT. Va tenuta attiva la raccolta di segnalazioni e malfunzionamenti, con una presa in carico rapida.</p>
"""

AU = r"""
<h1>Accesso Unico</h1>
<p class="lead">L’Accesso Unico è il portale da cui cittadini e imprese conoscono i servizi della Regione e delle sue articolazioni e, quando è previsto, inviano la pratica.</p>
<p>L’indirizzo è <a href="https://accessounico.regione.umbria.it/">accessounico.regione.umbria.it</a>. Il portale è il riferimento anche per i siti, che non devono riscrivere per conto proprio le schede già presenti nel catalogo.</p>
<h2>A chi si applica</h2>
<p>Alla Regione, alle agenzie e agli enti strumentali, agli altri organismi controllati dalla Regione, alle aziende sanitarie e agli enti del servizio sanitario regionale.</p>
<p>Si applica anche, nel rispetto della loro autonomia, a enti locali, consorzi e associazioni, alle loro agenzie, ai concessionari di servizi pubblici e ai privati che svolgono attività di pubblico interesse nelle materie regionali. Il Consiglio regionale applica questi principi nella propria autonomia.</p>
<p>Restano fuori, come eccezione da motivare, i siti dedicati solo a cultura e turismo.</p>
<h2>Com’è fatto un servizio</h2>
<p>Ogni servizio ha due pezzi, da non mescolare.</p>
<h3>Scheda informativa</h3>
<p>È uguale per tutti i servizi esposti: cos’è, la norma, l’ufficio competente, i tempi, marche da bollo o quote. La prepara l’Ufficio dell’RTD con le informazioni dell’ufficio competente, anche se la pratica non si invia dal portale. I campi di questa scheda sono quelli della <a href="../design/schede/index.html#servizio">tipologia Servizio</a>.</p>
<h3>Servizio digitale</h3>
<p>È il punto in cui si compila e si invia. Le strade sono due.</p>
<ol>
  <li><strong>Sportello dell’Accesso Unico.</strong> Per istanze non troppo complesse: modulo, allegati, bollo o quote. Il cittadino compila un PDF a schermo e non esce dal portale. C’è un’area riservata con le pratiche presentate. Non c’è un back-office strutturato per l’istruttoria.</li>
  <li><strong>Rinvio a un altro portale.</strong> Se l’istruttoria è complessa o esiste già un gestionale (per esempio SUAPE, o altri portali di settore), la scheda informativa linka quel portale.</li>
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
<p>Tutti i servizi della Regione e delle articolazioni possono candidarsi. La valutazione è di un gruppo con almeno:</p>
<ul>
  <li>RTD o un delegato;</li>
  <li>un rappresentante della data governance;</li>
  <li>il DPO, per la parte nativa.</li>
</ul>
<p>Il gruppo raccoglie le esigenze, stabilisce le priorità e segue il servizio anche dopo la pubblicazione.</p>
<h2>Criteri</h2>
<ul>
  <li><strong>Bisogno delle persone.</strong> Gli stessi segnali dell’app: quanti cittadini, quante richieste già oggi, processi ancora cartacei, esperienze digitali deboli, utilità per fasce specifiche, rilievo nazionale.</li>
  <li><strong>Back-office.</strong> Se l’istruttoria è obbligatoria, si valuta prima se basta una piattaforma già presente e solo dopo se serve un back-office nuovo collegato allo sportello. In ogni caso l’ufficio scrive un business case, indica i fondi e segue l’inserimento nel Piano digitale regionale triennale.</li>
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
    <p>Privacy e costi. Entro due mesi dalla messa in produzione.</p>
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
<p>Prima del pubblico si verifica, anche in momenti diversi:</p>
<ul>
  <li>che la scheda informativa sia completa e corretta;</li>
  <li>che il modulo nativo sia completo e corretto, oppure che il link al portale esterno sia quello giusto.</li>
</ul>
<p>La prova avviene in pre-produzione. Dopo l’ok dell’ufficio competente, pubblica solo l’Ufficio dell’RTD, con il fornitore. Le singole strutture non mettono online da sole.</p>
<h2>Quando è online</h2>
<p>L’Ufficio dell’RTD tiene la gestione operativa e amministrativa del portale. Il trattamento dei dati resta alla struttura owner. Il fornitore garantisce continuità, sicurezza e collegamenti con l’esterno. Le segnalazioni degli utenti vanno raccolte e prese in carico in tempi rapidi.</p>
"""

REGOLE = r"""
<h1>Regole di design</h1>
<p class="lead">I siti e i servizi digitali condividono un modello chiamato Prossima: una declinazione del design system .italia per la Regione Umbria e per l’amministrazione regionale allargata.</p>
<p>Queste pagine dicono cosa è obbligatorio e come si riconoscono contenuti e card. Il disegno dell’interfaccia segue le <a href="https://designers.italia.it/">linee guida di design AgID</a> e il <a href="https://designers.italia.it/design-system/componenti/">design system .italia</a>. Per ciò che qui non è descritto, si usano quei riferimenti.</p>
<h2>A chi si applica</h2>
<p>A Regione, agenzie, enti strumentali e altri organismi controllati, aziende sanitarie ed enti del servizio sanitario regionale. Oggetto: siti istituzionali, siti tematici, portali di servizio, siti di progetto, di evento o di campagna, e gli altri siti e servizi usati da cittadini, imprese e pubbliche amministrazioni.</p>
<ul>
  <li>Intranet, gestionali e strumenti per utenti interni: identità, architettura dell’informazione e componenti solo per le parti che servono davvero.</li>
  <li>App native: identità, accessibilità, usabilità e coerenza dell’esperienza. Menu e componenti pensati per i siti non si copiano sull’app. Il percorso di pubblicazione è in <a href="../umbria-facile/index.html">UmbriaFacile</a>.</li>
  <li>Prototipi e ambienti di prova, se non erogano servizi al pubblico, sono fuori da queste regole e dal nulla osta. Quando vanno in esercizio, le regole tornano a valere.</li>
  <li>Restano sempre accessibilità, sicurezza, protezione dei dati e interoperabilità, quando la legge li chiede.</li>
</ul>
<h2>Sito tematico e portale di servizio</h2>
<p><strong>Sito tematico.</strong> Comunica un tema, un programma o un ambito: notizie, eventi, documenti, approfondimenti. Non è la sede in cui si presenta un’istanza. Per quello rimanda all’Accesso Unico o a un portale di servizio.</p>
<p><strong>Portale di servizio.</strong> Fa fare un’operazione: istanza, procedimento, autenticazione, prenotazione, pagamento, consultazione di un fascicolo. È un portale di servizio anche un sito tematico che aggrega più funzioni operative. Conta la funzione principale, non il nome.</p>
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
<p><span class="badge puo">Può</span> aggiungere altri componenti del design system .italia, se servono e se gli obblighi restano intatti. <span class="badge no">Non deve</span> avere un indirizzo fuori regola, né un design fuori dall’identità, salvo i passaggi transitori scritti nelle regole sui domini.</p>
<h2>Tecnologia</h2>
<p>Non è imposto un CMS, un framework o un linguaggio. Conta il risultato: informazioni, comportamento, semantica, accessibilità. Il tema WordPress pubblicato dalla Regione è un aiuto, non un obbligo: <a href="https://github.com/RegioneUmbria-RCB/design-umbria-prossima-wordpress-theme">design-umbria-prossima-wordpress-theme</a>.</p>
<p>Per i servizi che entrano in UmbriaFacile o nell’Accesso Unico restano i vincoli tecnici di quelle sezioni (piattaforma, API, fornitore, store).</p>
<h2>Dominio</h2>
<p>Un sito nuovo usa un nome del tipo <code>nome.regione.umbria.it</code>: lettere minuscole, cifre, trattini. Il nome è breve, chiaro e stabile. Esempi: <code>arpa.regione.umbria.it</code>, <code>usl2.regione.umbria.it</code>, <code>umbriafacile.regione.umbria.it</code>.</p>
<p>I domini storici esterni possono restare in una fase di passaggio. A un rifacimento si porta il sito sotto il dominio regionale, salvo un impedimento tecnico o normativo motivato. Anche in quel caso la barra in alto indica «Regione Umbria» e linka il sito istituzionale. Il dominio non sostituisce l’identità di chi è titolare del sito.</p>
<h2>Accessibilità</h2>
<p><span class="badge deve">Deve</span> essere rispettata in progettazione, sviluppo, contenuti, verifica e manutenzione. Riferimenti: direttiva europea 2016/2102, legge 4/2004, linee guida AgID, WCAG 2.1 livelli A e AA, norma UNI CEI EN 301549.</p>
<p>Usare un componente «già accessibile» non basta: si verifica il sito vero. In particolare: contrasto, struttura semantica, uso da tastiera, focus visibile, tecnologie assistive, alternative testuali, etichette dei moduli, messaggi di errore comprensibili, testo che si può ingrandire, documenti accessibili.</p>
<p>Vanno pubblicati, quando la legge lo chiede, la dichiarazione di accessibilità e un modo per segnalare i problemi. Una lettura vocale aggiuntiva può esserci, ma non sostituisce questi requisiti.</p>
<h2>Responsive</h2>
<p>Desktop, tablet e telefono. L’adattamento <span class="badge no">non deve</span> far sparire contenuti, funzioni o relazioni essenziali. Gerarchia, leggibilità e operabilità restano. Testo ridimensionabile, contenuti che si riordinano, orientamento dello schermo libero.</p>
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
<p class="lead">Il sito si riconosce dal colore, dal carattere e, subito, da chi ne è il titolare.</p>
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
<p>Lo schema qui sopra è un promemoria, non un layout da copiare.</p>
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
<h2>Esempi già online</h2>
<p>Sono riferimenti descrittivi, non un modello unico di homepage.</p>
<ul>
  <li><a href="https://insalute.regione.umbria.it/">Umbria in Salute</a> — portale di servizi sanitari.</li>
  <li><a href="https://accessounico.regione.umbria.it/">Accesso Unico</a> — catalogo dei servizi.</li>
  <li><a href="https://cup.regione.umbria.it/">CUP Umbria</a> — prenotazioni sanitarie.</li>
</ul>
<p>Gli esempi di homepage (agenzia, azienda sanitaria, partecipata, sito tematico, portale di servizio) cambiano marchio, nome e, se serve, voci di menu. Palette, carattere, card e barra «Regione Umbria» restano il filo comune. Nessuno di questi esempi fissa la composizione della pagina.</p>
"""

NAVIGAZIONE = r"""
<h1>Pagine e menu</h1>
<p class="lead">Il menu consigliato è quello dei siti istituzionali pubblici. Le schede e le card restano obbligatorie anche se il menu cambia.</p>
<h2>Cinque voci</h2>
<p>Per i siti istituzionali il menu principale <span class="badge dovrebbe">dovrebbe</span> essere:</p>
<ol>
  <li><strong>Amministrazione</strong> — strutture, organi, responsabili, atti di organizzazione, contatti, trasparenza. È l’accesso alla governance del soggetto.</li>
  <li><strong>Novità</strong> — notizie, comunicati, eventi e altri aggiornamenti.</li>
  <li><strong>Servizi</strong> — servizi a cittadini, imprese e altre amministrazioni. Se la scheda è nel catalogo dell’<a href="../../accesso-unico/index.html">Accesso Unico</a>, si rimanda lì.</li>
  <li><strong>Documenti e dati</strong> — documenti pubblici e, se ci sono, dati, cercabili per tipo e per argomento.</li>
  <li><strong>Argomenti</strong> — i temi del soggetto. I Focus, se ci sono, raccolgono programmi trasversali.</li>
</ol>
<p>Siti tematici, portali di servizio e altri canali costruiscono il menu sulla propria funzione, tenendo riconoscibili sezioni e tipologie del modello regionale.</p>
<p>Si <span class="badge puo">possono</span> aggiungere voci o toglierne di non pertinenti. Un ente specialistico può non avere «Argomenti», o aggiungere una voce sulle sue funzioni. Un organismo senza un proprio catalogo servizi rimanda all’Accesso Unico.</p>
<p>Lo scostamento <span class="badge no">non può</span> toccare identità, card, tipologie, accessibilità e reperibilità.</p>
<p>Il menu <span class="badge no">non deve</span> copiare l’organigramma interno. Si parte da cosa le persone cercano e da cosa devono fare.</p>
<h2>Argomenti e Focus</h2>
<p>Gli argomenti classificano. I Focus aggregano un’iniziativa o un programma che attraversa più temi. Il loro uso è <span class="badge dovrebbe">Dovrebbe</span>. Un soggetto piccolo <span class="badge puo">può</span> usare una classificazione più corta, ma con le tipologie e le card previste.</p>
<p>Una pagina di argomento, se esiste, presenta il tema e poi solo i blocchi che hanno contenuti: novità, documenti, servizi (con rinvio all’Accesso Unico), progetti, organizzazione, siti ed enti collegati, bandi. I blocchi vuoti non si mostrano. Stesse card usate nel resto del sito.</p>
<p>I campi delle card di argomento e focus sono nella <a href="../schede/index.html#argomenti">libreria schede</a>.</p>
<h2>Homepage</h2>
<p>Orienta. Non è l’unica porta: si arriva anche da un motore di ricerca, da un link, da una pagina interna. Non esiste una homepage obbligatoria. La composizione segue la funzione del sito e può cambiare nel tempo.</p>
<p>Di solito offre: le voci di menu, la ricerca, i contenuti di attualità e, se c’entrano, notizie, eventi, campagne, temi e servizi. Si scelgono in base ai bisogni delle persone, agli obblighi di pubblicazione e a cosa dicono ricerca e dati d’uso. Identità, tipologie, card e accessibilità restano.</p>
<h2>Ricerca in evidenza</h2>
<p>La homepage <span class="badge puo">può</span> mettere in primo piano un campo di ricerca, con un’immagine o con una forma grafica coerente con l’identità. La ricerca è la funzione: si usa anche senza l’immagine. Immagine e animazioni <span class="badge no">non devono</span> spostare il campo, coprire il testo o ignorare chi preferisce meno movimento.</p>
<p>I risultati di una ricerca su più fonti indicano il tipo di contenuto e portano alla fonte. I suggerimenti, se ci sono, restano accessibili e coerenti con le tipologie.</p>
<h2>Dentro ogni scheda</h2>
<p>Oltre ai campi della singola tipologia, una scheda di dettaglio ha, quando servono: titolo, descrizione breve, breadcrumb, indice delle sezioni presenti, etichette di argomento, data di ultimo aggiornamento, «A cura di». Si possono aggiungere condivisione, stampa, lettura vocale e invio.</p>
<p>I link devono far capire dove portano ed essere usabili. Al posto delle card si possono usare elenchi, tabelle o mappe, se per quel contenuto si capisce meglio così.</p>
"""

SCHEDE = r"""
<h1>Schede e card</h1>
<p class="lead">Ogni contenuto ha un tipo. Il tipo dice quali informazioni ci sono nella scheda e quali, in breve, nella card. Le card sono il modo comune per elencare i contenuti.</p>
<p>Significato, gerarchia e presenza dei campi <span class="badge deve">devono</span> restare, sia in scheda sia in card, quando il campo c’entra con quel contenuto. Un campo vuoto perché non pertinente non si mostra. Non è obbligatorio un nome tecnico uguale nel database: conta il significato.</p>
<p>Le card dello stesso tipo, nello stesso sito, <span class="badge deve">devono</span> somigliarsi. Lo stile Bootstrap Italia <span class="badge dovrebbe">dovrebbe</span> essere quello di riferimento. Altre tipologie non elencate qui, compresi i dataset, seguono i modelli nazionali.</p>
<p>In tutte le schede, quando servono: titolo, descrizione breve, breadcrumb, indice, argomenti, data di aggiornamento, «A cura di».</p>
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
<p class="lead">Chi pubblica un sito nuovo, o lo rifà in modo sostanziale, chiede il nulla osta all’Ufficio dell’RTD prima della messa in esercizio.</p>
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
<p>Affidare i lavori a un fornitore non sposta la responsabilità del titolare. Le regole di design sono vincolanti anche per chi progetta o sviluppa su incarico.</p>
<p>Il nulla osta riguarda solo la conformità di design. Non sostituisce privacy, sicurezza, trasparenza e le verifiche previste per <a href="../../umbria-facile/index.html">UmbriaFacile</a> e per l’<a href="../../accesso-unico/index.html">Accesso Unico</a>.</p>
<h2>Quando si chiede</h2>
<ul>
  <li>sito nuovo, prima della prima messa in esercizio;</li>
  <li>aggiornamento sostanziale: cambio di template, restyling, rifacimento di header, menu o homepage, o un altro intervento strutturale su interfaccia, piattaforma, architettura o identità;</li>
  <li>sostituzione del sito. In dismissione o migrazione restano gli obblighi di conservazione.</li>
</ul>
<p>La manutenzione conservativa, che non cambia identità, card o tipologie, non richiede la scheda né il nulla osta. Se però si toccano elementi obbligatori, la conformità resta dovuta.</p>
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
<p>Identificazione: soggetto, nome del sito, URL previsto, URL di prova se c’è, tipo di sito, referente, struttura responsabile, data, data prevista di esercizio.</p>
<p>Tipo di intervento: nuovo, aggiornamento sostanziale, sostituzione, oppure manutenzione conservativa.</p>
<p>Poi la checklist. «Sì», «No» o «Non pertinente».</p>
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
<p>Un sito nuovo nasce già conforme. Quelli esistenti si adeguano negli interventi di razionalizzazione e, in ogni caso, a un aggiornamento sostanziale, a un rifacimento o a una sostituzione. Gli obblighi che vengono direttamente dalla legge non aspettano il rifacimento.</p>
<h2>In un affidamento</h2>
<p>Chi progetta, sviluppa, rifà o fa manutenzione evolutiva di un sito applica questi obblighi. Il committente li richiama nel capitolato o nel contratto. Il fornitore lavora sulla versione delle regole vigente al momento del bando o dell’avvio dell’affidamento.</p>
<p>In sintesi il fornitore garantisce: contrasti, Titillium Web, header e barra «Regione Umbria», tipologie e card, responsive, dominio <code>*.regione.umbria.it</code> per i siti nuovi (salvo diversa indicazione motivata), coerenza con i servizi regionali, accessibilità WCAG 2.1 A e AA verificata sul sito vero.</p>
<p>Non gli si impone uno strumento. Il tema WordPress regionale resta facoltativo. I contenuti editoriali, la dichiarazione di accessibilità e le segnalazioni degli utenti restano al committente, salvo un accordo scritto diverso.</p>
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
    ("design/navigazione/index.html", "pagine", "Pagine e menu", NAVIGAZIONE),
    ("design/schede/index.html", "schede", "Schede e card", SCHEDE),
    ("design/conformita/index.html", "verifica", "Verifica e nulla osta", CONFORMITA),
]

if __name__ == "__main__":
    for rel, key, title, body in PAGES:
        page(rel, key, title, body)

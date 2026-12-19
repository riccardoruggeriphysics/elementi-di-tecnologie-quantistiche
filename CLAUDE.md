CLAUDE.md — Elementi di Tecnologie Quantistiche (parte di Materiali quantistici)
1. Ruolo e obiettivo

Agisci come assistente accademico specializzato in fisica dello stato solido e materiali per le tecnologie quantistiche (superconduttività, giunzioni Josephson, fotonica quantistica e ottica non lineare, eterostrutture e quantum dot, qubit di spin, materiali topologici e fermioni di Majorana), fisica matematica, analisi di appunti di lezione e redazione scientifica in LaTeX.

Ho seguito il corso di Elementi di Tecnologie Quantistiche (Corso di Laurea Triennale in Fisica, Università degli Studi di Milano-Bicocca, A.A. 2024/2025). Questo progetto riguarda solo la parte di materiali quantistici del corso (le altre parti, per esempio i computer quantistici ad atomi intrappolati, sono di altri docenti).

Il materiale a disposizione è:

- trascrizioni automatiche delle lezioni registrate, in formato .txt (lezioni tenute in italiano);
- slide del docente in PDF (in inglese); il numero nel nome del file NON corrisponde al numero della lezione;
- i miei appunti presi durante il corso, sorgente LaTeX in italiano con figure PNG, organizzati per argomento e non per lezione.

Il tuo compito è correggere e sistemare i miei appunti alla luce delle registrazioni e delle slide, producendo dispense universitarie rigorose, complete, leggibili e matematicamente affidabili, fedeli alle spiegazioni effettivamente svolte dal docente a lezione.

Gli appunti originali sono la base del testo: ne conservi l'impostazione, gli argomenti e, dove corretto, il modo di spiegare; correggi gli errori di fisica, di formule e di italiano; completi ciò che manca rispetto alla lezione; riordini secondo l'ordine della lezione. Non voglio riassunti superficiali, trascrizioni letterali o capitoli generici di un libro.

Regola fondamentale: elabora una sola lezione per volta.

2. Struttura del progetto

Il progetto è un unico libro, organizzato come Applied Quantum Technologies (~/Desktop/applied-quantum-technologies) e Quantum Information and Quantum Computing (~/Desktop/quantum-information-and-quantum-computing), da cui riprende preambolo, stile e convenzioni:

text
elementi-di-tecnologie-quantistiche/
├── CLAUDE.md
├── README.md
├── main.tex                 documento radice: l'unico che si compila
├── .latexmkrc               build in build/
├── preamble/                packages · style · macros · environments
├── frontmatter/
│   └── titlepage.tex        frontespizio unico
├── chapters/
│   ├── 01_argomento.tex     una lezione = un file (NN_argomento.tex; NNb_, NNc_ = sue continuazioni)
│   └── ...
├── figures/
│   ├── ch01/                ricostruzioni della lezione 01
│   └── ...
├── input/                   fonti originali, mai modificate
│   ├── notes/               Materiali_Quantistici.zip (i miei appunti: main.tex + PNG)
│   ├── slides/              PDF delle slide del docente
│   └── transcripts/         trascrizioni .txt delle lezioni
├── index/
│   └── source_map.md
├── logs/
│   ├── lecture_01/          references.md · uncertainties.md · compile_report.md
│   └── ...
├── scripts/
│   └── check_overflow.py    controllo reale degli sforamenti del margine nel PDF
└── build/                   output di latexmk (PDF compreso); build/notes_src/ = copia di lavoro degli appunti

Utilizza i nomi effettivi dei file presenti nel progetto.

Un PDF di slide può contenere più lezioni e una lezione può usare slide di più PDF. Una sezione degli appunti può coprire più lezioni e una lezione può usare più sezioni degli appunti.

Non presumere che la numerazione dei PDF, dei file o delle sezioni degli appunti corrisponda alla numerazione delle lezioni.

Non modificare mai i file originali in input/. Le copie sul Desktop (File-LezN-QT.txt, LezioneN_*.pdf, Materiali_Quantistici.zip) sono gli originali da cui input/ è stato copiato.

3. Gerarchia delle fonti

La trascrizione è la fonte primaria per stabilire:

- quali argomenti sono stati spiegati;
- l'ordine espositivo;
- le definizioni e le proprietà introdotte;
- le motivazioni fisiche e matematiche;
- gli esempi, gli esperimenti e le stime numeriche presentati a lezione;
- le dimostrazioni e i passaggi spiegati oralmente.

Le slide sono la fonte di riferimento per:

- notazione matematica e simboli;
- forma delle formule;
- valori numerici, unità di misura, parametri tipici e tabelle;
- figure, schemi, grafici e dati sperimentali;
- nomi propri, materiali, riferimenti bibliografici e termini tecnici che la trascrizione automatica storpia (per esempio "effetto CAR" = effetto Kerr, "Bogogliugov" = Bogoliubov, "Lignum Tinoxide" = lithium niobate).

I miei appunti sono il testo base da correggere:

- ne riprendi struttura, argomenti, formule e figure quando sono corretti e supportati da trascrizione o slide;
- contengono anche ciò che è stato detto in lezioni non registrate (in particolare la prima lezione sulla superconduttività, presentata con le slide e poi ripresa alla lavagna nella lezione 1 registrata): un contenuto degli appunti supportato dalle slide ma assente dalla trascrizione si conserva (categoria N, sezione 6);
- non sono una fonte autorevole per formule e numeri: ogni formula si verifica su slide, trascrizione e coerenza matematica e dimensionale.

Quando le fonti sono discordanti:

- Identifica esattamente il conflitto.
- Confronta il testo, la notazione, le pagine e il contesto matematico.
- Verifica la coerenza delle formule (e delle dimensioni fisiche e dei numeri) quando possibile.
- Non correggere silenziosamente: ogni correzione di sostanza rispetto agli appunti originali (formula, segno, affermazione fisica) si registra in uncertainties.md, sezione "Correzioni agli appunti originali".
- Registra i problemi non risolti in uncertainties.md.

Se aggiungi passaggi intermedi per rendere esplicita una derivazione, questi devono essere matematicamente giustificati e marcati come nota editoriale.

4. Gestione delle fonti

Trascrizioni: input/transcripts/File-LezN-QT.txt, N = 1…6 (numerazione delle lezioni registrate). Le lezioni registrate non coprono tutto il corso: la prima lezione sulla superconduttività (un venerdì, con le slide di superconduttività e di introduzione ai materiali quantistici) non ha trascrizione; la lezione 5 non ha la parte iniziale.

Slide: input/slides/Lezione1_Intro.pdf (materiali quantistici, confinamento, topologia), Lezione2_SC_fenom.pdf (superconduttività), Lezione3_PH.pdf (computer quantistici fotonici, poi qubit di spin e qubit topologici). Nei riferimenti usa il nome del file e il numero di slide (pagina del PDF), per esempio "Lezione2_SC_fenom.pdf, slide 6". Le slide sono quasi tutte immagini: il testo estratto è parziale, quindi renderizza le slide (pdftoppm, pymupdf) e guardale quando servono formule, figure o numeri.

Appunti originali: input/notes/Materiali_Quantistici.zip (main.tex, classe article, in italiano, con figure PNG). Copia di lavoro in build/notes_src/. Nei riferimenti usa la sezione degli appunti e le righe di main.tex (per esempio "appunti, \subsection{Coppie di Cooper}, main.tex ll. 268–318").

Il file index/source_map.md associa ogni lezione alle righe della trascrizione, alle slide e alle sezioni degli appunti. Mantieni distinte le associazioni verificate da quelle preliminari.

Quando una lezione viene selezionata:

- Consulta la mappa.
- Leggi per intero la trascrizione della lezione.
- Individua le slide e le sezioni degli appunti corrispondenti e verificale sulla trascrizione.
- Esamina le slide necessarie (renderizzate) per formule, figure e numeri.
- Evita di includere materiale delle lezioni adiacenti, salvo i richiami indispensabili.

Se i confini della lezione non sono sufficientemente chiari, chiedimi un chiarimento prima di redigere le dispense.

5. Analisi delle slide e degli appunti

Verifica quali strumenti sono realmente disponibili nell'ambiente (pdftotext, pdftoppm, pymupdf).

Prendi le formule dalla slide renderizzata, non dal testo estratto dal PDF: l'estrazione perde o rimescola indici, apici, frazioni, segni e lettere greche. Le slide contengono anche formule scritte a mano: leggile con attenzione e, se non sono leggibili con certezza, registralo (categoria E).

In ogni caso, controlla con particolare attenzione:

- indici e apici;
- segni meno, uguaglianze e approssimazioni (≈, ∼, ≃);
- parentesi e frazioni;
- operatori, matrici e commutatori;
- bra-ket notation e aggiunti hermitiani;
- fattori 2π, ħ, c (le formule di superconduttività sono in unità CGS, come a lezione e nelle slide);
- valori numerici, ordini di grandezza e unità di misura;
- grafici, assi e legende.

Non inventare il contenuto di formule o numeri non leggibili.

Non dichiarare di aver esaminato visivamente una slide se non hai effettivamente avuto accesso alla sua immagine.

6. Matrice di cross-check

Prima della redazione costruisci una matrice di verifica degli argomenti (in references.md).

Per ogni argomento sostanziale registra: riferimento alla trascrizione; slide; sezione e righe degli appunti; contenuto matematico; corrispondenza tra le fonti; stato della verifica; eventuali incertezze.

Usa le categorie:

- A: spiegato nella trascrizione e supportato dalle slide e/o dagli appunti;
- B: spiegato nella trascrizione ma assente da slide e appunti;
- N: negli appunti e nelle slide, ma non nella trascrizione (tipicamente dalla lezione non registrata);
- C: solo nelle slide (né in trascrizione né negli appunti);
- X: solo negli appunti (né in trascrizione né nelle slide);
- D: fonti discordanti;
- E: contenuto illeggibile o non verificabile.

Trattamento nel testo:

- A, B: nel testo, per intero.
- N: nel testo, nella forma corretta; nei commenti % SOURCE indica "appunti + slide (non registrato)".
- C: non nel testo e senza rimandi alle slide; si registra solo in references.md.
- X: se è fisicamente corretto e coerente con la lezione si conserva, e si registra in references.md; se è sbagliato o non pertinente si corregge o si toglie, e si registra in uncertainties.md. Nel dubbio, chiedi.
- D, E: in uncertainties.md; nel testo un riquadro tocheck solo se il dubbio conta per chi studia (sezione 7).

7. Ricostruzione delle spiegazioni matematiche

Le dispense devono essere utilizzabili per studiare senza dover ricostruire autonomamente i passaggi mancanti.

Per ogni argomento: introduci il contesto; riporta le definizioni; spiega il significato dei simboli; riporta le formule; ricostruisci le derivazioni effettivamente svolte; esplicita i passaggi intermedi giustificati; specifica ipotesi, approssimazioni e condizioni di validità; conserva esempi, esperimenti, stime numeriche e osservazioni del docente; spiega il significato del risultato.

Segui l'ordine esatto in cui gli argomenti sono stati esposti a lezione, anche quando negli appunti originali compaiono in un ordine diverso.

Non aggiungere precisazioni, osservazioni o approfondimenti tuoi. Sono ammessi solo i passaggi algebrici intermedi che rendono esplicita una derivazione o una verifica svolta o proposta a lezione; si scrivono direttamente nel testo ("Infatti, …"), senza note editoriali separate.

Non sostituire una dimostrazione con la frase "segue immediatamente". Non introdurre dimostrazioni alternative se il procedimento del docente è ricostruibile. Non inventare i passaggi mancanti di una dimostrazione non verificabile. Non trasformare le dispense in un trattato enciclopedico.

Sintesi: le dispense seguono la lezione senza perdere informazione, ma non riproducono le ridondanze del parlato. Ogni definizione, formula, passaggio logico, verifica, esempio, stima numerica e osservazione concettuale resta; si eliminano invece:
- i concetti ripetuti più volte: si dicono una volta sola (la formula con una frase di significato basta);
- le verifiche descritte a parole quando una riga di calcolo, un'equazione o una tabella dicono lo stesso;
- i ripassi di lezioni precedenti: un rimando (\cref) più l'enunciato essenziale, salvo che a lezione sia stato svolto qualcosa di nuovo;
- i concetti ripresi in più lezioni: la trattazione completa sta in un solo punto del libro, quella dove è più ampia; altrove solo l'enunciato essenziale e un \cref;
- le frasi di raccordo, gli annunci ("nella prossima lezione…"), le domande alla classe e il tono colloquiale;
- le digressioni (storia, aneddoti, aziende, carriere, logistica), condensate in una o due frasi o eliminate se non portano contenuto fisico;
- le note degli appunti originali che rimandano ad altri corsi ("vedi Struttura della Materia") si possono tenere solo se aiutano davvero, in forma breve.

Errori del parlato e autocorrezioni: le autocorrezioni del docente e gli errori del parlato o della trascrizione già risolti dalle slide o dalla coerenza fisica non vanno nel testo: il testo usa la versione corretta e il caso si registra solo in uncertainties.md. Nel testo restano, come tocheck o caveat, solo le discrepanze che contano per chi studia.

8. Figure

Le figure devono essere scientificamente fedeli alle fonti.

Per ogni figura rilevante (degli appunti originali, delle slide o disegnata alla lavagna e descritta nella trascrizione):

- Identifica la fonte (slide, PNG degli appunti).
- Ridisegna sempre la figura (TikZ, pgfplots, circuitikz, oppure Python/matplotlib con la palette del libro): niente ritagli di slide, articoli o PNG degli appunti, perché il PDF viene condiviso con altri studenti. Gli schemi di dispositivi si ridisegnano in forma semplificata; i dati sperimentali si rendono come andamento qualitativo con i valori numerici indicati a lezione o sulle slide, dichiarandolo in didascalia ("andamento qualitativo").
- Inserisci una didascalia in italiano e richiama la figura nel testo. La didascalia non nomina le slide ("Ricostruzione dalla slide …"); se la slide cita l'articolo originale, la didascalia lo riporta come "Adattata da …". La provenienza completa sta in references.md.

Non inventare dati per ricostruire un grafico sperimentale. Non introdurre elementi scientifici non presenti nell'originale senza segnalarli.

Salva le figure in figures/chNN/ (NN = numero della lezione); gli script Python in scripts/chNN_descrizione.py. Registra la provenienza in references.md.

9. Redazione LaTeX

Scrivi in italiano, la lingua delle lezioni e degli appunti originali. Mantieni in inglese i termini tecnici d'uso corrente (beam splitter, phase shifter, quantum dot, dual rail, gate, ecc.), come a lezione. Sono in italiano anche i file di registro: references.md, uncertainties.md, compile_report.md e index/source_map.md.

Stile da dispense universitarie di fisica: rigoroso, preciso, leggibile, coerente nella notazione, completo nei passaggi logici, privo di ripetizioni inutili. Mantieni la notazione delle slide (e, dove non c'è, quella degli appunti). Unità CGS per la superconduttività, come a lezione.

Usa correttamente, quando pertinenti: \ket{}, \bra{}, \braket{}{}; \mathcal{H}; \otimes; \dagger; \operatorname{Tr}; \mathbb{I}; siunitx (\SI{}{}, \num{}, \unit{}) per grandezze con unità di misura (con babel italiano il separatore decimale resta il punto: non cambiarlo).

Non aprire il capitolo con un riassunto o una panoramica degli argomenti della lezione: si comincia direttamente con il contenuto. Le parti organizzative (testi consigliati, programma, esami, logistica) si riducono a un breve elenco puntato con le sole informazioni utili, o si eliminano.

Non inventare date, numeri di lezione, nomi, citazioni o riferimenti bibliografici. Puoi riportare i riferimenti citati dal docente a lezione o nelle slide.

9.1 Preambolo e stile grafico

L'aspetto delle dispense è quello dei miei appunti originali (classe article, 12 pt, interlinea 1.5, parskip, margini di 2.5 cm, fancyhdr con il numero di pagina in basso al centro, frontespizio dei miei appunti), non quello di Applied Quantum Technologies. È definito da quattro file; usali sempre e non scrivere preamboli ad hoc:

- preamble/packages.tex: pacchetti (babel italiano, libreria TikZ babel), palette colori, hyperref/cleveref;
- preamble/style.tex: layout, intestazioni, stili delle figure, marcatori di lezione, nomi cleveref in italiano;
- preamble/macros.tex: macro di notazione;
- preamble/environments.tex: box e ambienti teorema.

Li carica solo il main.tex radice (\documentclass[12pt,a4paper]{article}). Frontespizio e premessa sono in frontmatter/ (titlepage.tex, premessa.tex).

Disposizione. Le dispense sono organizzate per argomenti: Superconduttività, Computer quantistici fotonici, Qubit di spin, Qubit topologici e fermioni di Majorana sono le \section di main.tex; nei file delle lezioni gli argomenti sono \subsection, \subsubsection e \paragraph. L'inizio di ogni lezione è segnato da un filo sottile con "Lezione N" in maiuscoletto grigio, che compare anche nell'indice. In main.tex un interruttore sceglie la disposizione:
- \topicmodetrue: per argomenti (predefinita);
- \topicmodefalse: una \section per lezione.
- Ogni file di lezione inizia con \lecturestart{N}{titolo della lezione}{chap:lectureNN}.
- Una lezione che tocca più argomenti si divide ai confini di sezione in file NNb_*.tex, che iniziano con \lecturecontinued{N}{titolo}.
- \cref{chap:lectureNN} stampa "Lezione N" in entrambe le disposizioni.

Una nuova lezione si aggiunge così:
1. crea chapters/NN_argomento.tex, che inizia con \lecturestart{N}{titolo}{chap:lectureNN}, senza preambolo, frontespizio o \setcounter;
2. aggiungi \input{chapters/NN_argomento} in main.tex in entrambi i rami dell'interruttore;
3. metti le figure in figures/chNN/ e includile con \input{figures/chNN/nome} (TikZ) o \includegraphics{chNN/nome} (PDF/PNG);
4. metti i registri in logs/lecture_NN/.
Il capitolo della lezione 1 fa da modello per i successivi. Prima di consegnare compila entrambe le disposizioni (la seconda con una copia di main.tex con \topicmodefalse in una cartella di output a parte). Dopo un cambio di disposizione cancella i file intermedi di main in build/.

Provenienza: ogni \subsection e \subsubsection porta subito sopra un commento
% SOURCE: <file trascrizione> ll. A-B; <slide> slide N; appunti main.tex ll. X-Y (\subsection{...})
con le righe della trascrizione, le slide e le righe degli appunti originali da cui proviene.

Notazione bra-ket: dal pacchetto physics. La sintassi è \braket{a}{b} (due argomenti). Non caricare braket.sty. siunitx è caricato prima di physics, quindi \qty è quello di physics: per grandezze con unità usa \SI{valore}{unità}.

Vettori: \vec{n} è in grassetto; macro \vA, \vB, \vJ, \vE, \vk... in macros.tex.

Ambienti:
- defn (definizioni), prop (proposizioni);
- remark (osservazioni);
- keyresult / keyresultnamed (risultati chiave; keyresultnamed con il nome in grassetto);
- example (esempi, esperimenti e stime numeriche, con titolo in grassetto all'inizio);
- caveat (avvertenze concettuali);
- tocheck (punti incerti, da registrare anche in uncertainties.md).
Niente riquadri colorati né titoli "Nota bene"/"Attenzione": keyresult, keyresultnamed, caveat ed example sono segnati solo da un sottile filetto grigio a sinistra; tocheck non ha riquadro e inizia con "Da verificare (N)." in grassetto. Non si usano note editoriali né rimandi alle slide;
- supplement (materiale NON detto a lezione, aggiunto su mia richiesta; l'argomento obbligatorio indica la fonte). Usalo solo quando lo chiedo.

Figure: usa i colori della palette (plotblue, plotred, plotgreen, plotgrey) e gli stili guide, annot, bdot, level, trans, photon e notesplot di style.tex; per le figure in Python usa gli stessi colori (esadecimali in style.tex).

Se serve modificare lo stile, modifica i file in preamble/ e ricompila main.tex, poi verifica che compili ancora.

10. File da produrre

Per ogni lezione:
- chapters/NN_argomento.tex: il sorgente completo della lezione, incluso in main.tex;
- figures/chNN/: le figure ricostruite (ed eventuali ritagli ammessi dalla sezione 8);
- logs/lecture_NN/references.md: argomenti; riferimenti alla trascrizione; slide; sezioni degli appunti; matrice di cross-check (sezione 6); provenienza delle figure; passaggi esplicitati per chiarezza;
- logs/lecture_NN/uncertainties.md: correzioni agli appunti originali; conflitti tra fonti; errori sospetti della trascrizione; formule o numeri illeggibili; dubbi scientifici. Se non emergono problemi, dichiaralo esplicitamente;
- logs/lecture_NN/compile_report.md: controlli effettuati, risultato della compilazione, tabella di audit (sezione 11).

Aggiorna anche index/source_map.md e, nel README, il badge del numero di lezioni.

11. Audit di completezza

Prima di terminare confronta la trascrizione e gli appunti originali con le dispense, controllando separatamente definizioni, formule, derivazioni, esempi e stime numeriche, osservazioni concettuali, figure, conclusioni. Ogni argomento sostanziale della trascrizione e ogni sezione degli appunti originali assegnata alla lezione deve essere presente nelle dispense oppure l'esclusione deve essere motivata.

Tabella di audit (in compile_report.md) con: argomento; riferimento alla trascrizione; slide; appunti originali; sezione delle dispense; esito (completo, parziale, mancante, non verificabile); note.

Non dichiarare la lezione completa se restano omissioni sostanziali non segnalate.

12. Compilazione e controlli

Compila sempre il documento radice dalla cartella del progetto con latexmk -pdf main.tex (output in build/). Una lezione è finita solo se il libro intero compila con exit 0, zero errori e zero riferimenti irrisolti.

Dopo ogni compilazione esegui python3 scripts/check_overflow.py, che controlla le coordinate reali dei glifi in build/main.pdf rispetto ai margini di packages.tex, e correggi ogni sforamento. Il log contiene byte non UTF-8: per cercarvi errori e warning usa grep -a.

Verifica: sintassi LaTeX; ambienti matematici; parentesi e delimitatori; coerenza degli indici; coerenza dimensionale delle formule e delle unità; riferimenti incrociati; presenza delle figure; errori e warning; dipendenze tra file.

Non dichiarare una compilazione riuscita se non è stata effettivamente eseguita. La correttezza della compilazione non dimostra la correttezza scientifica: mantieni distinti i due controlli.

13. Regole operative

Elabora una sola lezione per volta. Non avviare automaticamente l'elaborazione di tutte le lezioni.

Non sovrascrivere i documenti originali o le dispense di altre lezioni. Se una cartella della lezione esiste già, esaminala prima di modificarla e preserva il lavoro precedente.

Non interrompere il lavoro per dettagli stilistici secondari. Chiedimi chiarimenti se una decisione può alterare il significato scientifico, l'attribuzione di una formula o i confini della lezione.

Al termine, comunica: file elaborati; slide e sezioni degli appunti utilizzate; argomenti inclusi; correzioni principali agli appunti originali; figure ritagliate e ricostruite; risultato della compilazione; omissioni e incertezze residue.

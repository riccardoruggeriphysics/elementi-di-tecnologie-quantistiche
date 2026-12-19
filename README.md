# Elementi di Tecnologie Quantistiche — Materiali quantistici

![University](https://img.shields.io/badge/University-Milano--Bicocca-8A1538)
![Academic Year](https://img.shields.io/badge/A.A.-2024%2F25-4B5563)
![Lectures](https://img.shields.io/badge/Lezioni-6%2F6-2563A6)
![Status](https://img.shields.io/badge/Status-Completo-2E7D4F)
![Built with LaTeX](https://img.shields.io/badge/Built%20with-LaTeX-008080?logo=latex&logoColor=white)
![Language](https://img.shields.io/badge/Lingua-Italiano-2E7D4F)

Dispense della parte di materiali quantistici del corso di Elementi di Tecnologie Quantistiche (Corso di Laurea Triennale in Fisica, Università degli Studi di Milano-Bicocca, A.A. 2024/25): superconduttori, computer quantistici fotonici, qubit di spin, qubit topologici e fermioni di Majorana. Le dispense rivedono gli appunti presi a lezione da Riccardo Ruggeri alla luce delle registrazioni delle lezioni e delle slide del docente, con l'aiuto di Claude (Anthropic). Il PDF compilato è in [`build/main.pdf`](build/main.pdf).

> Sono appunti di studenti, non materiale ufficiale del corso, e non sono stati rivisti dal docente.

## Struttura

```
main.tex                  documento radice: è il file da compilare
.latexmkrc                configurazione della compilazione (output in build/)

preamble/
  packages.tex            tutti i \usepackage (babel italiano). L'ordine conta: leggere i commenti
  style.tex               margini, intestazioni, stili delle figure, marcatori di lezione
  macros.tex              notazione: \vA, \vB, \vJ, \Pz, ...
  environments.tex        keyresult, caveat, example, tocheck, defn, prop,
                          remark, supplement

frontmatter/
  titlepage.tex           frontespizio
  premessa.tex            premessa

chapters/                 una lezione = un file (NN_argomento.tex; NNb_ = sua continuazione)
figures/chNN/             figure ridisegnate in TikZ/pgfplots, una cartella per lezione

input/                    fonti originali, mai modificate (solo in locale)
  notes/                  gli appunti originali (zip del sorgente LaTeX)
  slides/                 le slide del docente
  transcripts/            trascrizioni delle lezioni (.txt)

index/source_map.md       mappa lezioni ↔ righe delle trascrizioni ↔ slide ↔ appunti (solo in locale)
logs/lecture_NN/          references.md, uncertainties.md, compile_report.md (solo in locale)
scripts/check_overflow.py controllo reale delle equazioni che escono dal margine nel PDF
build/                    tutto ciò che è generato (PDF compreso)
```

## Compilazione

Da terminale, nella cartella del progetto:

```bash
latexmk -pdf main.tex               # compilazione completa → build/main.pdf
latexmk -pvc main.tex               # ricompila a ogni salvataggio
latexmk -C                          # pulisce build/
python3 scripts/check_overflow.py   # testo che esce dal margine (richiede pymupdf)
```

In VS Code, LaTeX Workshop compila `main.tex` a ogni salvataggio (vedi `.vscode/settings.json`).

## Disposizione

Lo stile è quello degli appunti originali: classe `article`, 12 pt, interlinea 1.5. Le dispense sono organizzate per argomenti, in quattro sezioni: *Superconduttività*, *Computer quantistici fotonici*, *Qubit di spin*, *Qubit topologici e fermioni di Majorana*. Un filo sottile con "Lezione N" segna dove inizia ogni lezione, anche nell'indice.

Un interruttore in `main.tex` sceglie la disposizione:

```latex
\topicmodetrue    % per argomenti (predefinita)
\topicmodefalse   % una sezione per lezione
```

Dopo il cambio cancellare `build/main.aux`, `main.toc`, `main.fls` e `main.fdb_latexmk`.

## Come leggere le dispense

| Segno | Significato |
|-------|-------------|
| Filetto grigio a sinistra | Risultati chiave, avvertenze ed esempi |
| **Da verificare (N).** | Punti in cui la registrazione o le slide non sono chiare, o le fonti non concordano |
| *Andamento qualitativo* (in didascalia) | Grafico di dati sperimentali ridisegnato: riporta l'andamento e i valori indicati a lezione, non i dati |

## Aggiungere una lezione

1. Creare `chapters/NN_argomento.tex`, che inizia con `\lecturestart{N}{titolo}{chap:lectureNN}` (i file di continuazione con `\lecturecontinued{N}{titolo}`); dentro, le sezioni sono `\subsection` e `\subsubsection`.
2. Aggiungere `\input{chapters/NN_argomento}` in `main.tex` in entrambi i rami dell'interruttore.
3. Creare `figures/chNN/` per le figure e `logs/lecture_NN/` per i registri.

Le regole complete sono in `CLAUDE.md`.

## Diritti

Le slide del docente e il contenuto da esse derivato restano di proprietà del docente e sono destinati allo studio personale degli studenti del corso. Le figure sono ridisegnate; dove la figura originale viene da un articolo, la didascalia lo cita.

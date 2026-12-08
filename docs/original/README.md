# EDEN — Humanity & AI Observatory

**Concept e visione: Claudio Terzi · 8 dicembre 2026 · Edizione fondativa 0.3**

## Avvio
Aprire `index.html` in un browser con JavaScript attivo. L'interfaccia, il classificatore e il simulatore non richiedono rete o account; i collegamenti alle fonti richiedono Internet. La versione 0.2 precedente è inclusa senza modifiche. Il risultato di Claude dell'8 dicembre 2026 è richiamato mediante il suo link originale, non riprodotto integralmente.

## Stato delle consegne
- **Funzionante:** pagina HTML, nove caselle narrative, simulatore deterministico, quattro traiettorie qualitative, esportazione JSON delle simulazioni, proposta di metodo e piano pilota.
- **Documentato:** cinque fonti pubbliche di partenza; dati di contesto in `registro_fonti.json` con unità e limiti.
- **Non ancora operativo:** raccolta e revisione automatica, archivio pubblico firmato, serie storiche omogenee, calibrazione delle soglie, audit indipendente, costituzione dell'organizzazione, reclutamento e finanziamento del pilota.
- La classificazione è una regola sperimentale per casi con esiti e garanzie definiti, non un modello statistico dell'intera umanità. Le finestre temporali sono appuntamenti di verifica e non date previste di transizione.

## Principio di indipendenza
Il codice e i dati devono essere portabili e controllabili senza dipendenza obbligatoria da un singolo servizio o modello. Gli apporti di qualunque IA sono proposte da controllare. Nessuna IA, azienda, finanziatore o fondatore può modificare unilateralmente una lettura già pubblicata senza una correzione tracciabile. La pubblicazione del codice con licenza aperta e dei dati riutilizzabili è una proposta da approvare rispettando i diritti di terzi e la privacy.

## Protocollo pilota
1. Fissare prima dei test perimetro, domande, versione delle IA, definizioni, criteri di valutazione e di astensione. Casi sintetici e set di verifica non usato per ottimizzare il sistema.
2. Usare 30 casi di informazione amministrativa e sul lavoro, confrontando il metodo manuale con quello assistito. Verificare fonti, errori, tempo di verifica e rilavorazione, costi e possibilità di ricorso. Tenere separati i casi con rischi critici.
3. Se disponibili, coinvolgere fino a 20 volontari informati e consenzienti e tre revisori indipendenti. Nessuna automazione di decisioni legali o sociali, nessuna raccolta di dati sensibili. Valutazione cieca ove praticabile. Il campione è esplorativo.
4. Pubblicare risultati aggregati con denominatori, dati mancanti, intervalli quando statisticamente giustificati, esiti negativi, limiti e conflitti. Consentire replica con un secondo fornitore e confronto con un riferimento semplice.
5. Solo dopo dati comparabili e validazione esterna valutare eventuali indicatori compositi e previsioni temporali. Il progetto non deve generare una data per forza.

## Verifiche tecniche
`test_eden.py` richiede Python, Playwright e Chromium. Modificare il percorso dell'eseguibile se necessario. I test automatizzati hanno verificato 216 combinazioni del classificatore, 4 preset, 9 scenari, 4 traiettorie, esportazione JSON e 3 larghezze di schermo. Sono stati eseguiti caricando l'HTML direttamente nel DOM in Chromium, perché l'ambiente blocca la navigazione file://. Il collaudo non certifica la validità sociale o scientifica del metodo, né l'apertura dei file su tutti i dispositivi.

© 2026 Claudio Terzi. Tutti i diritti riservati; licenze da concordare. Elaborazione assistita da ChatGPT; contributo della scacchiera di Claude attribuito. Non costituisce consulenza legale o previsione convalidata.

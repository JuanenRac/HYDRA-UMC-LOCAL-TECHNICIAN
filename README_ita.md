<!-- =============================================================================
HYDRA-UMC-LOCAL-TECHNICIAN - Local, policy-gated maintenance assistant
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/HYDRA_UMC_BANNER.svg" alt="HYDRA-UMC-LOCAL-TECHNICIAN banner" width="100%">
</p>

# 🤖 HYDRA-UMC-LOCAL-TECHNICIAN

<p align="center"><a href="README.md">🇺🇸 English</a> | <a href="README_spa.md">🇪🇸 Español</a> | <a href="README_fra.md">🇫🇷 Français</a> | 🇮🇹 <b>Italiano</b> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 简体中文</a> | <a href="README_jpn.md">🇯🇵 日本語</a> | <a href="README_por.md">🇵🇹 Português</a></p>

### 🛡️ Tecnico IA Locale con Permessi Controllati da Politica

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Language-Python%203.11%2B-blue.svg" alt="Language">
  <img src="https://img.shields.io/badge/Core-stdlib%20only-brightgreen.svg" alt="Core">
  <img src="https://img.shields.io/badge/Phase-1%2C%203%20%26%204%20of%206%20complete-367BF5.svg" alt="Phase">
  <img src="https://img.shields.io/badge/Tests-546%20passing-2ea44f.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.2.8-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-0F6CBD.svg" alt="Maturity">
</p>

---

**Controllo di onestà - cosa funziona davvero oggi:** la policy dei livelli di rischio (`policy/risk_levels.py`), l'elenco fisso di strumenti consentiti (`policy/tool_matrix.py`), i cinque validatori di contratto (`contracts.py` + `contracts/*.schema.json`), il confine di difesa dalle injection (`knowledge/trust.py`, `knowledge/redaction.py`), l'indice di conoscenza TF-IDF locale (`knowledge/index.py`, Fase 1), tutti i 10 strumenti OBSERVE dichiarati con un handler reale (`orchestrator/dispatch.py` + `orchestrator/allowlist.py`: `service.status`, `storage.usage`, `network.port_status`, `network.connectivity`, `system.temperature`, `manifest.read`, `logs.read`, `process.list`, `update.pending`, `knowledge.search`), la costruzione reale di `EvidenceBundle`/`MaintenanceProposal` (`escalation/evidence.py`, `escalation/proposal.py`, Fase 4), e una vera CLI su tutto quanto sopra (`tools list`/`tools call`/`escalation evidence`/`escalation propose`, prima porzione della Fase 5) sono testati (546 test più 149 subtest superati tra `tests/unit/` e `tests/adversarial/`) - le Fasi 1, 3 e 4 sono complete, la Fase 5 è avviata. `update.pending` richiede la dipendenza opzionale `hydra-umc-updater` (extra `update-check`) per verificare GitHub davvero, e degrada onestamente (`available: false`) senza di essa. Nessun modello è incorporato (l'assistente opzionale si collega a un endpoint di chat configurato e scrive solo consigli) e non esiste alcuna integrazione con HYDRA-UMC-SERVER in nessuna parte di questo repository, e nulla in questo codice può ancora agire su un `MaintenanceProposal` - il resto della Fase 5 (l'API integrata con HYDRA-UMC-SERVER, e la voce), nella Roadmap più sotto restano interamente aspirazionali, senza alcun codice dietro. Vedi `CHANGELOG.md` per ciò che è stato consegnato esattamente finora.

**Risultati firmati.** Un `ToolResult` ora nomina il `tool` che lo ha prodotto e, quando è configurata una chiave locale (`HYDRA_UMC_LOCAL_TECHNICIAN_RESULT_KEY`, o `..._FILE` che indica un file, di 16 caratteri o più, fuori dal repository), porta una `signature`: HMAC-SHA256 sul JSON canonico dell'intero risultato. La costruzione di un pacchetto di evidenze rifiuta allora un risultato non firmato, falsificato o presentato per un altro strumento; senza chiave nulla viene firmato e nulla rifiutato, come prima. Entrambi i campi sono opzionali nel contratto, quindi i risultati precedenti restano validi.

**Strumenti opzionali, chiusi per impostazione predefinita.** `journal.read` (il journal di systemd di un'unità dell'elenco consentito) e `server.metrics` (i campioni numerici di un endpoint di metriche dell'elenco consentito) vengono rifiutati, prima di leggere qualsiasi cosa, finché il file di configurazione non li attiva (`tools.journalRead.enabled`, `tools.serverMetrics.enabled`); non sono tra i dieci qui sopra.

---

> **Stato di sicurezza (safety e security):** questo ecosistema non è un sistema di sicurezza certificato. Non esiste ancora un percorso E-STOP hardware, né limiti o interblocchi imposti dal firmware; i comandi di movimento hanno mosso macchine reali solo su una stampante 3D e una macchina pick and place (non su una CNC né su un laser), e nessun arresto qui è una funzione di sicurezza; le immagini firmware sono controllate con CRC-32 e una firma Ed25519, e una compilazione di rilascio rifiuta le chiavi di sviluppo pubblicate (i bootloader di URTC dietro il relè non usano più una chiave condivisa: la scheda principale verifica un record Ed25519 rispetto a una tabella di chiavi pubbliche, e una scheda di espansione installa un'immagine solo se la scheda principale le ha confermato proprio quell'immagine); TLS e TLS reciproco sono opzionali e disattivati per impostazione predefinita; nessuna scheda propria è stata ancora assemblata o provata. Leggi la [base di sicurezza](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md) e il [modello delle minacce](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md) prima di fidarti di qualsiasi affermazione qui per la sicurezza di una persona.

---

## 📋 In breve

| | |
|---|---|
| Versione | `0.2.8` |
| Maturità | Funzionale |
| Test | 546 (`python -m pytest -q tests`) |
| Tecnologia | Python 3.11+ / JSON Schema / HailoRT GenAI (optional, later phase) / systemd (cm5 role, Linux only) |
| Destinazione | Il Raspberry Pi CM5 di una cella HYDRA-UMC |
| Su hardware reale | Solo simulato: provato con emulatori, test double o simulatori; per questa versione non risulta alcuna esecuzione su hardware reale |

**Vai a:** [Panoramica](#-panoramica) · [Architettura](#-architettura) · [Avvio rapido](#-avvio-rapido) · [Test](#-test) · [Struttura del repository](#-struttura-del-repository) · [Progetti correlati](#-progetti-correlati)

## 🚦 Stato del progetto

Ogni riga è una parte di questo repository e il semaforo dice a che punto è oggi. È scritta in base a ciò che il repository può mostrare (test, compilazioni, esecuzioni), non a ciò che è previsto.

🟢 Fatto e verificato · 🟡 Funziona, con limiti noti · 🟠 Fatto a metà o non ancora verificato · 🔴 Non fatto o non funzionante

| Area | Stato | Cosa significa qui |
|---|---|---|
| Software | 🟡 | Funziona per il suo scopo principale; la verifica di onestà di questo README elenca ciò che manca ancora |
| Test | 🟢 | 546 test automatici, eseguiti a ogni modifica |
| Hardware reale | 🟠 | Solo simulato: provato con emulatori, test double o simulatori; per questa versione non risulta alcuna esecuzione su hardware reale |
| Interfaccia e protocolli | 🟡 | Le rotte o i messaggi offerti sono documentati e provati con un client; non tutti i client li hanno ancora usati |
| Integrazione | 🟠 | I suoi messaggi e le sue rotte sono verificati rispetto ai contratti condivisi dell'SDK; non ha ancora funzionato insieme all'apparecchiatura reale |
| Sicurezza | 🟡 | Il controllo degli accessi, i limiti d'ingresso o le firme sono implementati e provati su un computer; nessuno al di fuori del progetto li ha rivisti |
| Distribuzione | 🟠 | Esiste un installatore; non è ancora stato eseguito come servizio sul banco prova CM5 |
| Esercizio | 🟠 | Scrive log; non ha ancora un endpoint di metriche o di stato |
| Documentazione | 🟢 | README in otto lingue, verificato rispetto al manifesto a ogni modifica |

## 🎯 Panoramica

HYDRA-UMC-LOCAL-TECHNICIAN è un'IA locale specializzata per lo stesso
ecosistema HYDRA-UMC: osserva, spiega, diagnostica e propone
manutenzione per i servizi e i nodi dell'ecosistema stesso - non allena
mai un nuovo modello fondazionale, e non agisce mai generando testo. La
sua piattaforma target è la CM5, con l'acceleratore Hailo-10H una volta
installato, ma la Fase 0 non ha bisogno di nessuno dei due: tutto in
questa consegna è puro Python che valida dati puri.

**Principio non negoziabile:** l'IA non ottiene mai autorità generando
una risposta. La politica, i permessi e la conferma umana decidono ogni
azione reale - mai le parole stesse del modello.

Questa consegna porta otto pezzi reali e utili in modo indipendente:

1. **Politica dei livelli di rischio** (`policy/risk_levels.py`) - sei
   livelli ordinati, da `INFORM` a `PHYSICAL_ACTION`, ognuno con una
   politica reale e testata (se può leggere uno strumento, se può
   mutare, se richiede conferma, se è implementato). I due livelli
   superiori sono dichiarati solo per completezza del contratto -
   davvero non implementati in nessuna parte di questo codice.
2. **Matrice degli strumenti** (`policy/tool_matrix.py`) - una lista
   bianca fissa di dieci nomi reali di strumenti di livello `OBSERVE`. Un
   nome di strumento assente da questo dizionario non può mai essere
   chiamato, punto - tutti i 10 sono già collegati a un handler reale
   (vedi i punti 5 e 6 più sotto).
3. **Contratti reali** (`contracts/*.schema.json` + `contracts.py`) -
   `ToolRequest`, `ToolResult`, `MaintenanceProposal`, `EvidenceBundle` e
   `PatchVerificationReport`, ciascuno con un file JSON Schema normativo
   e un validatore Python equivalente, solo stdlib, copiato da esso
   campo per campo.
4. **Confine di difesa contro l'injection** (`knowledge/trust.py` +
   `knowledge/redaction.py`) - il contenuto non affidabile (un README,
   una riga di log, un messaggio di commit) è sempre avvolto come
   `UntrustedText`, un tipo senza alcun metodo che possa mai produrre
   una chiamata a uno strumento. L'unico modo reale per costruire un
   `ToolRequest` prende campi già tipizzati e già separati, e rifiuta
   qualsiasi nome di strumento non registrato o non implementato prima
   ancora che l'oggetto esista.
5. **Orchestratore di strumenti** (`orchestrator/dispatch.py` +
   `orchestrator/allowlist.py`, Fase 3) - `dispatch_tool_request()`
   esegue davvero un `ToolRequest` già validato e restituisce un
   `ToolResult` reale: `service.status` (`systemctl is-active` reale),
   `storage.usage` (`shutil.disk_usage`), `network.port_status` (una
   vera sonda socket), `network.connectivity` (una vera richiesta HTTP
   GET che riporta il codice di stato reale dell'endpoint - una verifica
   genuinamente diversa da `network.port_status`, la stessa distinzione
   reale che il proprio `inventory.py` di HYDRA-UMC-OPS-AGENT traccia tra
   una semplice connessione TCP e un vero GET di salute),
   `system.temperature` (il vero percorso sysfs della zona termica
   Linux), `manifest.read` (una vera lettura di
   `hydra-umc.project.json`), `logs.read` (una coda limitata e redatta
   di un file di log in whitelist), `process.list` (una vera
   corrispondenza di sottostringa in whitelist contro
   `/proc/<pid>/cmdline`), e `update.pending` (riutilizza la vera
   scoperta GitHub e il confronto di versioni di HYDRA-UMC-UPDATER,
   dipendenza opzionale). Nessuno di questi accetta direttamente un
   percorso/host/porta/URL/nome unità/pattern grezzo - solo un nome
   simbolico breve risolto tramite un `OrchestratorConfig` fisso, così
   che il testo di un documento avvelenato non possa mai nominare un
   bersaglio reale arbitrario, solo un nome già in whitelist.
   Ciò che restituisce un gestore è limitato e oscurato al confine: la riga di comando di un processo, un estratto di conoscenza e le righe di log di un pacchetto di evidenze passano per la stessa redazione dei segreti di `logs.read`, `manifest.read` restituisce solo quattro stringhe brevi e `network.connectivity` segnala un reindirizzamento invece di seguirlo.
6. **Indice di conoscenza recuperabile** (`knowledge/index.py`, Fase 1)
   - un vero motore di ricerca TF-IDF locale
   (tokenize/build_index/search), portato senza modifiche dal già
   testato `index.py` di HYDRA-UMC-DOCS-QA, più una nuova ingestione
   limitata per fonti Markdown (frammenti per intestazione) e JSON (un
   intero file per frammento - un manifesto o uno schema di contratto
   non viene mai utilmente diviso a metà oggetto). Collegato come
   decimo strumento, `knowledge.search`, tramite il nuovo
   `resolve_knowledge_source()` di `orchestrator/allowlist.py`: chi
   chiama può nominare solo una fonte simbolica già in whitelist, mai un
   percorso grezzo, e ogni corrispondenza reale restituita resta
   avvolta come `UntrustedText` prima di lasciare l'handler. La
   scansione stessa è limitata (numero di file, dimensione per file)
   anche per una radice legittimamente in whitelist - mai alla cieca,
   mai tutto il disco.
7. **Escalation: prove e proposte** (`escalation/`, Fase 4) -
   `evidence.assemble_evidence_bundle()` trasforma un lotto reale di
   `ToolResult` già eseguiti e già validati in un `EvidenceBundle` reale,
   seguendo lo stesso schema del `incident.py` di HYDRA-UMC-OPS-AGENT:
   derivazione pura da dati già osservati, mai una chiamata IA.
   `proposal.propose_maintenance()` è un costruttore/validatore reale per
   `MaintenanceProposal` - deliberatamente NON un generatore, poiché non
   esiste ancora un motore di inferenza e il principio non negoziabile di
   questo progetto esclude di inventare una diagnosi. Oggi solo un
   operatore umano fornisce `diagnosis`/`steps`/`rollback`; l'unica vera
   salvaguardia che questo modulo aggiunge è che ogni voce di
   `citedEvidence` deve corrispondere letteralmente al campo `evidence`
   di un risultato di strumento già osservato, altrimenti la proposta
   viene rifiutata del tutto. `confirmationRequired` non è mai
   configurabile da chi chiama - è sempre esattamente ciò che la policy
   di `policy/risk_levels.py` già dice per il rischio dichiarato della
   proposta. Nulla in questo codice può ancora agire su un
   `MaintenanceProposal`.
8. **Superficie CLI** (`cli.py`, prima vera porzione della Fase 5) -
   `tools list`/`tools call` e `escalation evidence`/`escalation
   propose` danno per la prima volta a ogni pezzo sopra una vera riga di
   comando (finora ognuno era raggiungibile solo da un test). Non
   aggiunge autorità propria: `tools call` costruisce un `ToolRequest`
   con lo stesso `build_tool_request_from_model_output()` che ogni test
   già chiama e lo esegue con lo stesso `dispatch_tool_request()` -
   raggiunge sempre e solo uno strumento di livello OBSERVE, poiché
   nulla al di sopra di OBSERVE è implementato in questo codice.
   `--config` carica un vero `OrchestratorConfig` da un file JSON (o
   ricade su `default_config()`); resta impossibile nominare un
   percorso/host/porta grezzo direttamente sulla riga di comando.

```
$ hydra-umc-local-technician contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
VALID: tests/fixtures/tool_request.valid.json (ToolRequest)

$ hydra-umc-local-technician contracts validate tests/fixtures/tool_request.invalid.json --contract ToolRequest
INVALID: tests/fixtures/tool_request.invalid.json (ToolRequest): ...
```

Non c'è invocazione di default/senza argomenti né interfaccia grafica in
questa consegna - vedi [docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md)
per la superficie di comandi reale e completa.

## 🧩 Ruolo in HYDRA-UMC

**HYDRA-UMC-LOCAL-TECHNICIAN** è l'assistente di manutenzione locale dell'ecosistema: osserva, spiega e propone, e il testo di un modello non è mai un'autorità per agire. I suoi strumenti sono ammessi e in sola lettura, e ciò che trova viene consegnato a persone o a `HYDRA-UMC-OPS-AGENT` come prove e proposte.

> **Piattaforma:** dove questo README dice CM5, intende il banco pilota che funziona oggi; la piattaforma di destinazione di HYDRA-UMC è un NVIDIA Jetson Orin NX da 16 GB, un progetto non costruito né provato.

## 🏛️ Architettura

<p align="center">
  <img src="images/architecture.svg" alt="HYDRA-UMC-LOCAL-TECHNICIAN architecture" width="100%">
</p>

### ARCHITETTURA E DECISIONI DI PROGETTAZIONE

- **L'IA non ottiene mai autorità generando una risposta.** Ogni
  decisione di progettazione di questa consegna esiste per proteggere
  questo unico principio - vedi
  [docs/SECURITY_MODEL.md](docs/SECURITY_MODEL.md) per il modello
  completo.
- **Uno strumento deve essere registrato prima di poter mai essere
  chiamato.** `TOOL_MATRIX` di `policy/tool_matrix.py` è l'elenco
  completo e fisso; che `lookup_tool()` restituisca `None` è un rifiuto
  incondizionato, mai un caso in cui indovinare un livello di rischio
  predefinito.
- **Il contenuto non affidabile non può mai diventare un comando.** La
  difesa è architetturale (un tipo senza alcun metodo che produca uno
  strumento), non un filtro che tenta di riconoscere testo "simile a
  un'istruzione" - un gioco perso in partenza contro un'injection di
  prompt determinata. Vedi
  `tests/adversarial/test_injection_defense.py`, il criterio di uscita
  letterale della stessa Fase 0.
- **La fonte normativa di un contratto è il suo file JSON Schema.** Gli
  elenchi di campi e i validatori di `contracts.py` sono copiati da
  `contracts/*.schema.json`, campo per campo, seguendo la stessa
  convenzione di `validation.py` di HYDRA-UMC-SDK - non una seconda
  fonte di verità indipendente.
- **L'oscuramento dei segreti è una copia condivisa.** `knowledge/redaction.py` è l'oscuramento mantenuto da HYDRA-UMC-SDK (`tools/canonical/redaction.py`), identico a quello dell'agente operativo e verificato con gli stessi casi comuni (`tests/redaction_vectors.json`).
- **Ogni richiesta di strumento può essere verificata.** Con `--audit-log PERCORSO` (o `HYDRA_UMC_LOCAL_TECHNICIAN_AUDIT_LOG`, o `auditLog` nel file di configurazione) ogni richiesta viene scritta in un giornale JSONL di sola aggiunta prima dell'esecuzione e il suo esito dopo, oscurato, ogni riga concatenata alla precedente con il suo SHA-256 e ruotata per dimensione. Una richiesta che non si può registrare non viene eseguita; `audit-verify PERCORSO` controlla la catena. Disattivato per impostazione predefinita.
- **`PRIVILEGED_CHANGE` e `PHYSICAL_ACTION` restano non implementati.**
  Una porta deliberata e permanente finché non esistano un design
  dedicato, un percorso di autorizzazione separato e, per l'azione
  fisica, veri interlock - non una svista da completare più avanti.
- **Il recupero di conoscenza è limitato e in whitelist, mai alla
  cieca.** `knowledge.search` indicizza solo una radice già in whitelist
  (`resolve_knowledge_source()` di `orchestrator/allowlist.py`), e la
  scansione stessa è limitata da un vero limite di numero di file e di
  dimensione per file - "mai addestrato alla cieca su tutto il disco"
  vale anche per una radice che un operatore ha già deciso essere
  sicura.
- **Questa consegna dichiara, recupera e valida soltanto - non agisce
  ancora.** Non esiste ancora un motore di inferenza, né una vera
  esecuzione di strumenti oltre OBSERVE, né un'integrazione con
  HYDRA-UMC-SERVER in nessuna parte di questo repository.

## 🖼️ Schermate

Catturate su un banco di prova con dati di esempio inventati e senza alcuna installazione reale dietro.

<p align="center">
  <img src="images/screenshots/tools.png" alt="Strumenti" width="100%">
</p>

<p align="center"><em>Gli strumenti registrati, ciascuno con il suo livello di rischio.</em></p>

<p align="center">
  <img src="images/screenshots/tool-results.png" alt="Risultati degli strumenti" width="100%">
</p>

<p align="center"><em>Ciò che gli strumenti hanno osservato, con la prova di ogni risultato.</em></p>

<p align="center">
  <img src="images/screenshots/proposals.png" alt="Proposta di manutenzione" width="100%">
</p>

<p align="center"><em>Una proposta di manutenzione con prove, passi, controlli e ripristino; la conferma una persona.</em></p>

## 🚀 Avvio rapido

Richiede Python 3.11 o successivo.

```bash
./build.sh  # Linux, macOS (build.bat on Windows)
./run.sh contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
./run.sh --version
```

## 🧪 Test

546 test automatici si eseguono con `python -m pytest -q tests`. Non richiedono hardware né nulla al di fuori di questa macchina.

La CI esegue `HYDRA_UMC_CI=1 python tools/ci_validate.py`, che controlla il manifesto, i documenti, gli otto README e le immagini.

## 🏗️ Compilazione e rilascio

```bash
chmod +x build.sh   # una sola volta
./build.sh          # crea .venv, pip install -e ".[dev]", verifica + test
./run.sh contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
./run.sh --version
```

Su Windows: `build.bat`, poi `run.bat contracts validate ...` /
`run.bat --version`. `build-test.sh`/`.bat` esegue la stessa verifica di
sintassi Python non mutante che esegue già il workflow di CI di questo
progetto, senza toccare la versione del progetto né il CHANGELOG - NON
esegue la suite di test; esegui `./build.sh`/`build.bat` (o
`pytest tests/` direttamente) per la suite di test locale completa.

**Risoluzione dei problemi**

- `contracts validate` esce con codice `1` e `INVALID: ...`: leggi il
  messaggio - nomina il campo esatto e il motivo, non solo che qualcosa
  è fallito. Consulta [docs/CONTRACTS.md](docs/CONTRACTS.md) per la
  forma reale attesa di ciascuno dei cinque contratti.
- Un test in `tests/adversarial/` fallisce: è il criterio di uscita
  letterale della stessa Fase 0 - tratta ogni fallimento lì come una
  vera regressione del confine di difesa contro l'injection, mai come un
  test da allentare.

## 📂 Struttura del repository

<p align="center">
  <img src="images/repository-structure.svg" alt="Repository structure of HYDRA-UMC-LOCAL-TECHNICIAN" width="100%">
</p>

<details>
<summary>Versione testuale dell'albero</summary>

```text
HYDRA-UMC-LOCAL-TECHNICIAN/
├── src/hydra_umc_local_technician/   codice sorgente
│   ├── policy/                       matrice degli strumenti, livelli di rischio, modalità di esecuzione
│   ├── knowledge/                    indice, livelli di fiducia, oscuramento
│   ├── orchestrator/                 Fase 3 + Fase 1 - tutti i 10 gestori reali di strumenti OBSERVE, completo
│   ├── escalation/                   Fase 4 - vero assemblaggio di EvidenceBundle + costruzione di MaintenanceProposal, completo
│   ├── contracts.py                  Validatore reale, solo stdlib, per i cinque contratti minimi
│   ├── cli.py                        Fase 5 - contracts validate, tools list/call, escalation evidence/propose, --version, serve
│   ├── assistant.py                  assistente aperto opzionale: qualsiasi endpoint di chat, solo consigli
│   ├── webapi.py                     API locale di sola lettura: solo GET, loopback di default, token fuori da loopback, oscurata e limitata
│   └── webui/                        l'interfaccia offline a pagina singola: index.html, app.js, app.css e i18n/ in otto lingue
├── contracts/                        File JSON Schema normativi (draft 2020-12) per i cinque contratti
├── tests/                            test automatici
├── configs/                          configurazione di esempio e runbook
├── docs/                             documenti del progetto
├── tools/                            strumenti del progetto e controlli della CI
├── images/                           Banner e schermate del README
├── .github/                          workflow di CI e modelli di segnalazione
├── build.sh / build.bat              venv + installazione editabile + verifica + test
├── run.sh / run.bat                  Inoltra un comando CLI reale
├── bump_version.py                   Incremento di versione stile contachilometri (eseguito solo dal comando `bump` esplicito)
├── bump_manifest_version.py          Sincronizza la versione di hydra-umc.project.json con quella nativa (--sync)
├── CHANGELOG.md                      cosa è cambiato in ogni versione
├── build-test.sh                     controllo di build senza modifiche
├── hydra-umc.project.json            manifesto: versione, maturità, famiglia
├── pyproject.toml                    metadati del pacchetto
└── test.sh                           esegue i test
```

</details>

## 🗺️ Roadmap e limiti noti

**Limiti noti oggi**

Questa versione porta la Fase 0, la Fase 1, la Fase 3 e la Fase 4. Ciò che resta, in ordine di fase:

- **Fase 1 - Conoscenza recuperabile (completa).** Un indice locale e
  versionato di documentazione, manifesti, contratti e runbook
  approvati - mai addestrato alla cieca su tutto il disco.
  `knowledge/index.py` porta senza modifiche la ricerca TF-IDF già
  testata di HYDRA-UMC-DOCS-QA e aggiunge un'ingestione limitata e in
  whitelist per fonti Markdown e JSON, collegata come decimo strumento
  di livello OBSERVE, `knowledge.search`.
- **Fase 2 - Assistente aperto (avviata: la connessione, non un modello).** Un assistente opzionale (`assistant.py`, `assistant ask`) invia un pacchetto di prove verificato e oscurato, o un file di testo, a qualsiasi endpoint di chat compatibile con OpenAI e stampa un consiglio per una persona. Il codice non nomina né raccomanda alcun modello: indirizzo, nome del modello, chiave, limiti e prompt di sistema sono impostazioni del file di configurazione. È chiuso per impostazione predefinita, interroga solo un indirizzo di loopback a meno che il proprietario non lo apra, non segue mai un reindirizzamento, oscura ciò che invia e ciò che riceve, e il suo testo non è mai una proposta, un passo né un'approvazione. Eseguire un piccolo modello sull'acceleratore Hailo-10H resta aperto finché la compatibilità reale non è verificata sull'hardware.
- **Fase 3 - Orchestratore di strumenti (completa: 9 su 9 dichiarati).** Codice
  deterministico che collega tutti i gestori reali di strumenti di
  livello `OBSERVE` a `TOOL_MATRIX`, con la politica applicata a ogni
  chiamata. `service.status`, `storage.usage`, `network.port_status`,
  `network.connectivity`, `system.temperature`, `manifest.read`, `logs.read`, `process.list` e `update.pending` sono
  già reali (`orchestrator/dispatch.py`).
- **Fase 4 - Proposte e prove (completa).** Costruzione reale di
  `MaintenanceProposal` ed `EvidenceBundle` (`escalation/`), con
  escalation verso il futuro ruolo di Developer Node di
  HYDRA-UMC-DEV-SERVER. `evidence.assemble_evidence_bundle()` deriva un
  pacchetto reale da `ToolResult` già osservati;
  `proposal.propose_maintenance()` valida e fonda una proposta fornita
  da un umano contro prove reali - non la genera mai, poiché non esiste
  ancora un motore di inferenza. Nulla in questo codice può ancora agire
  su un `MaintenanceProposal`.
- **Fase 5 - Interfaccia utente (avviata: la porzione CLI).** Un'API
  locale integrata in HYDRA-UMC-SERVER/Studio, poi una CLI, poi la voce -
  senza mai aggirare i confini di politica e conferma già stabiliti dalla
  Fase 0. La porzione CLI è reale da subito: `tools list`/`tools call` e
  `escalation evidence`/`escalation propose` (`cli.py`) raggiungono ogni
  pezzo reale sopra attraverso lo stesso codice già testato e già forzato
  dalla policy, deliberatamente limitato a ciò che vive in questo stesso
  repository. L'API integrata con HYDRA-UMC-SERVER e la voce restano
  lavoro separato, tra repository, per una consegna futura.

- **Fase 5 - API locale di sola lettura e pagina web (seconda parte).** `serve` (`webapi.py`, `webui/`) mostra ciò che il tecnico ha già prodotto: il registro degli strumenti, i file ToolResult, EvidenceBundle e MaintenanceProposal di una directory di dati, i manifesti dei progetti e l'indice dei documenti delle fonti di conoscenza consentite. Risponde solo a GET (ogni altro metodo riceve 405), ascolta su `127.0.0.1` salvo indicazione contraria e in tal caso richiede un token bearer di almeno 24 caratteri, trova gli elementi elencando le proprie cartelle (mai unendo un percorso della richiesta), oscura ogni risposta come fa la CLI e limita tutte le dimensioni. La pagina unica non richiede nulla da internet ed è disponibile in inglese, spagnolo, tedesco, francese, italiano, giapponese, cinese e portoghese del Portogallo. Vedi [docs/WEB_API.md](docs/WEB_API.md).

Il resto della Fase 5 non esiste ancora in questo repository - vedi
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) per ciò che ogni fase
restante include ed esclude esplicitamente, e
[docs/SECURITY_MODEL.md](docs/SECURITY_MODEL.md) per gli invarianti di
sicurezza che ogni fase deve continuare a rispettare.

## 🌍 Lingue

Questo README e i documenti del repository esistono in otto lingue: inglese, spagnolo, tedesco, francese, italiano, giapponese, cinese e portoghese (Portogallo). Sono scritti insieme e la CI verifica che gli otto file abbiano le stesse sezioni e gli stessi link. Questo repository non ha uno schermo né un catalogo di messaggi propri, quindi non ci sono stringhe di interfaccia da tradurre.

## 🔗 Progetti correlati

Questo progetto fa parte dell'ecosistema robotico HYDRA-UMC dello stesso autore (JuanenRac / Electro Hobby 3D). Utile da conoscere, poiché una richiesta potrebbe in realtà riguardare uno di questi anziché questo repository.

**Direttamente Correlati**
- **[HYDRA-UMC-COGNITIVE-NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)** — l'hub di integrazione della pipeline cognitiva Hailo-10 su cui girerà il futuro motore di inferenza di questo tecnico.
- **[HYDRA-UMC-OPS-AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)** — proprietario del ciclo di vita degli incidenti di manutenzione (prova, diagnosi, cambiamento approvato da un umano, deploy canary, verifica); il proprio `knowledge/redaction.py` di questo tecnico è un porting diretto del suo già testato `log_redaction.py`, e una fase futura fa l'escalation di veri pacchetti di prove verso di esso, senza mai aggirare il proprio flusso di approvazione.
- **[HYDRA-UMC-DEV-SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)** — il futuro Developer Node a cui una fase successiva invierà un `EvidenceBundle` reale per lo studio, il test e la preparazione di una patch revisionata - mai un canale diretto e automatico di patching.
- **[HYDRA-UMC-SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)** — definirà i contratti condivisi e versionati con cui i propri `contracts/*.schema.json` locali di questo progetto sono pensati per riconciliarsi, una volta che esisteranno anche lì.
- **[HYDRA-UMC-SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)** — il futuro punto di ingresso autenticato che ospiterà il proprio endpoint, sessioni, ruoli e traccia di audit di questo tecnico.

**Anche Parte dell'Ecosistema**

*Nucleo Hardware e Piattaforma*
- **[HYDRA-UMC](https://github.com/JuanenRac/HYDRA-UMC)** — il progetto della scheda madre del braccio robotico: host NVIDIA Jetson Orin NX + STM32H757 dual-core (la CM5 resta il banco pilota), pensato per coordinare fino a 8 bracci utensile via CAN-OTA/SPI-OTA (firmware in fase iniziale; nessuna scheda assemblata per ora).
- **[HYDRA-UMC-OS](https://github.com/JuanenRac/HYDRA-UMC-OS)** — strato prodotto riproducibile di Raspberry Pi OS per la CM5: agente in sola lettura, config/profili validati, provisioning WiFi al primo contatto.

*Backend Principale e Client*
- **[HYDRA-UMC-STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)** — dashboard di controllo web con visualizzazione 3D multi-robot in tempo reale.
- **[HYDRA-UMC-SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)** — centro di comando desktop (PySide6) per più server contemporaneamente.
- **[HYDRA-UMC-ANDROID-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)** — app di controllo Android nativa con login biometrico e un companion Wear OS abbinato.
- **[HYDRA-UMC-IOS-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)** — app di controllo iOS/iPadOS (SwiftUI) con sincronizzazione WebSocket in tempo reale.
- **[HYDRA-UMC-DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)** — interfaccia touch nativa per lo schermo DSI da 7" a bordo, integrata direttamente sulla CM5.
- **[HYDRA-UMC-EDITOR-URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)** — creatore/editor grafico desktop di URDF che carica i modelli finiti nel catalogo di STUDIO.
- **[HYDRA-UMC-EDITOR-STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)** — editor desktop di modelli STL, che trasforma/sostituisce/rimuove/aggiunge veri pezzi nello stesso catalogo di modelli modificato anche da HYDRA-UMC-EDITOR-URDF.
- **[HYDRA-UMC-BRIDGE-AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)** — barriera di coordinamento per flotte AGV/AMR tramite un publisher MQTT VDA 5050 (testato solo contro una flotta emulata).
- **[HYDRA-UMC-BRIDGE-CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)** — coordinatore ad alto livello per celle CNC con accesso a stato/byte di controllo GRBL (testato solo contro un emulatore).
- **[HYDRA-UMC-BRIDGE-DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)** — barriera di coordinamento per droidi con zampe/umanoidi, con un mittente di comandi per Boston Dynamics Spot (testato solo contro un emulatore).
- **[HYDRA-UMC-BRIDGE-LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)** — coordinatore per celle laser che legge 3 segnali GPIO di chiave/involucro/interblocco (testato solo contro un chip simulato; non può armare né far partire un laser).
- **[HYDRA-UMC-BRIDGE-OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)** — coordinatore sicuro di alto livello del flusso schede per pick-and-place OpenPnP.
- **[HYDRA-UMC-BRIDGE-PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)** — confine di coordinamento sicuro per stampanti 3D Moonraker/Klipper, con comandi di lavoro realmente controllati.
- **[HYDRA-UMC-BRIDGE-ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)** — coordinatore con un trasporto ROS 2 rclpy importato in modo lazy (non ancora eseguito contro un'installazione ROS 2).
- **[HYDRA-UMC-BRIDGE-UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)** — barriera di coordinamento per UAV dotati di fotocamera, con un mittente di comandi MAVLink (testato solo contro un emulatore).

*Piattaforma Strumenti URTC*
- **[URTC](https://github.com/JuanenRac/URTC)** — firmware per la scheda fisica Universal Robot Tool Controller, 25+ profili strumento su bus CAN.
- **[URTC-FLASHER](https://github.com/JuanenRac/URTC-FLASHER)** — strumento grafico desktop per flashare schede URTC, CAN-OTA più SWD/JTAG a chip completo.
- **[URTC-TESTER](https://github.com/JuanenRac/URTC-TESTER)** — strumento di diagnostica CAN dal vivo desktop per schede URTC, un pannello per profilo strumento.
- **[URTC-WEB-STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)** — alternativa da browser a URTC-TESTER via Web Serial API, senza installazione locale.
- **[URTC-GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)** — gateway davanti al bus CAN di URTC: elenco di identificatori consentiti, limite di frequenza e chiave di sessione; software provato su computer, non ancora su un bus reale.

*Nodo di Visione IA (Hailo-8)*
- **[HYDRA-UMC-VISION-NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)** — hub di integrazione della pipeline di visione Hailo-8, con una verifica reale di prontezza hardware per fase.
- **[HYDRA-UMC-DETECTION-HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)** — registro reale di modelli compilati con verifica di caricamento sicuro per architettura/checksum Hailo.
- **[HYDRA-UMC-VISION-STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)** — pipeline GStreamer reale + generatore di config MediaMTX con un vero confine di integrazione HailoRT.
- **[HYDRA-UMC-VISUAL-SERVOING-API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)** — legge di correzione Position-Based Visual Servoing con autorizzazione condizionata allo stato di zona; ancora nessuna stima di posa da telecamera.
- **[HYDRA-UMC-SAFETY-ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)** — logica v0 di violazione zona, freschezza di calibrazione e richiesta E-STOP che legge le posizioni degli oggetti da un file; nessun rilevatore la alimenta e nessun E-STOP fisico è ancora collegato.

*Nodo Cognitivo IA (Hailo-10)*
- **[HYDRA-UMC-VLA-ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)** — codifica/decodifica reale di action-token e generazione di traiettoria per un modello Visione-Linguaggio-Azione.
- **[HYDRA-UMC-VOICE-UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)** — front-end vocale reale (VAD + parser di intenti) con un relay verso Watch limitato e con conferma.
- **[HYDRA-UMC-SEMANTIC-PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)** — scomposizione di compiti reale basata su regole e recupero semantico degli errori sui codici di errore MCU.
- **[HYDRA-UMC-DOCS-QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA)** — ricerca documentale reale TF-IDF solo stdlib sulla propria documentazione Markdown di questo ecosistema.

*Orchestrazione e Sciame*
- **[HYDRA-UMC-ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)** — hub di integrazione con un vero contratto di report di salute gRPC/Protobuf e macchina a stati di missione.
- **[HYDRA-UMC-JOB-DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)** — coda di lavori reale basata su priorità con deduplicazione, su una vera API HTTP.
- **[HYDRA-UMC-NODE-HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)** — vero watchdog di salute della flotta basato su gRPC, con proprio retry/backoff e rilevamento di discrepanza di identità.
- **[HYDRA-UMC-PATH-PLANNER-3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)** — pianificatore reale di traiettoria 3D basato su RRT con validazione reale di collisione ostacoli/spazio di lavoro.
- **[HYDRA-UMC-SWARM-SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)** — sincronizzazione di stato CRDT LWW-Element-Map reale, testata per proprietà per la convergenza multi-cella.

*Gemello Digitale e Simulazione*
- **[HYDRA-UMC-TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)** — hub di integrazione del motore di gemello digitale, con un vero contratto di sincronizzazione di compatibilità delle versioni.
- **[HYDRA-UMC-HIL-BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)** — router hardware-in-the-loop con un interblocco software di collisione tra simulazione e hardware reale (testato senza hardware reale).
- **[HYDRA-UMC-PHYSICS-REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)** — cinematica diretta reale e validazione dei limiti di giunto su un sottoinsieme URDF reale.
- **[HYDRA-UMC-SYNTHETIC-DATA-GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)** — generatore procedurale reale di scene 2D con esportazione di annotazioni YOLO/COCO.

*Dati e Analisi*
- **[HYDRA-UMC-DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)** — archivio reale di serie temporali con sqlite3 e una vera API HTTP di ingestione/query.
- **[HYDRA-UMC-ANOMALY-DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)** — rilevatore di anomalie reale via FFT + baseline statistica, con monitoraggio della deriva.
- **[HYDRA-UMC-PRODUCTION-REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)** — calcolo reale di OEE/disponibilità sullo storico DATALAKE, con esportazione CSV riproducibile.
- **[HYDRA-UMC-TELEMETRY-COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)** — pipeline reale di ingestione CAN/WebSocket verso DATALAKE, con deduplicazione di sequenza.

*Gateway Industriale*
- **[HYDRA-UMC-GATEWAY-INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)** — hub di integrazione che si collega a protocolli industriali, con un vero strato di lista bianca di comandi/backpressure.
- **[HYDRA-UMC-OPCUA-SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)** — spazio di indirizzamento OPC-UA reale, verificato con una vera sessione client di protocollo binario.
- **[HYDRA-UMC-MQTT-BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)** — broker MQTT reale con autenticazione opzionale per client e ACL sui topic.
- **[HYDRA-UMC-MTCONNECT-ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)** — veri endpoint XML `/probe` e `/current` MTConnect con output in modalità degradata.

*Strumenti Complementari*
- **[HYDRA-UMC-DASHBOARD-AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)** — pannelli di Riepiloghi Intelligenti ed Evidenziazione Anomalie su DATALAKE/ANOMALY-DETECTOR, con un fallback statistico onesto.
- **[HYDRA-UMC-TOOL-CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)** — CLI di flotta con un vero e stabile contratto di codici di uscita, un client reale e dal vivo della propria API di HYDRA-UMC-SERVER.
- **[HYDRA-UMC-WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)** — app companion WearOS con schemi di avviso aptico e un relay vocale verso il telefono abbinato (non ancora eseguita su un orologio fisico).
- **[HYDRA-UMC-CONNECTOR-HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)** — catalogo di capacità di adattatori esterni, solo GET per progettazione.
- **[HYDRA-UMC-OS-REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)** — costruisce un'immagine fresca della CM5 dal sorgente, un altro fratello di "Ecosystem Operations".
- **[HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)** — strumento amministrativo desktop che scopre, clona e aggiorna ogni repository di questo ecosistema.
- **[URTC-SMART-RACK](https://github.com/JuanenRac/URTC-SMART-RACK)** — firmware per un rack di montaggio schede con decodifica reale dell'ID strumento e logica di preriscaldamento Smart Idle.
- **[URTC-VISION-TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)** — firmware più un vero companion di visione Python per una testa di ispezione termica/RGB.

## 📚 Documentazione

Dove leggere di più:

* **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** — scopo, i cinque pezzi target, architettura target, e relazioni con l'ecosistema.
* **[docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md)** — ogni sottocomando, i suoi flag, e il contratto di codici di uscita.
* **[docs/CONTRACTS.md](docs/CONTRACTS.md)** — la forma reale, campo per campo, dei cinque contratti.
* [Base di sicurezza dell'ecosistema](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md)
* [Modello delle minacce dell'ecosistema](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md)
* [Registro delle modifiche di questo repository](CHANGELOG.md)
* [Licenza di questo repository](LICENSE.md)

## 🤝 Contribuire e comunità

* Prima di una pull request esegui `HYDRA_UMC_CI=1 py -3 tools/ci_validate.py` (oppure `HYDRA_UMC_CI=1 python3 tools/ci_validate.py`): deve stampare `CI_VALIDATION=PASS`. Non eseguire `build.sh` né `build.bat` per questa verifica; compilare non è verificare.
* I otto README sono scritti da un'unica fonte in HYDRA-UMC-DOCS; non modificarli a mano. Cambia la fonte e riscrivili con `tools/make_readmes.py`.
* Non affermare in un README ciò che non è stato eseguito: scrivi «simulato» o «non provato su hardware» quando è la verità.
* Vedi [CONTRIBUTING.md](CONTRIBUTING.md), il [codice di condotta](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) e [SUPPORT.md](SUPPORT.md).

## 👤 AUTORE

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 LICENZA

GPL-3.0-or-later - [LICENSE](LICENSE).

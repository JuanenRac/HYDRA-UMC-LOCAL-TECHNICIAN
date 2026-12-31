<!-- =============================================================================
HYDRA-UMC-LOCAL-TECHNICIAN - Local, policy-gated maintenance assistant
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/HYDRA_UMC_BANNER.svg" alt="HYDRA-UMC-LOCAL-TECHNICIAN banner" width="100%">
</p>

# 🤖 HYDRA-UMC-LOCAL-TECHNICIAN

<p align="center"><a href="README.md">🇺🇸 English</a> | <a href="README_spa.md">🇪🇸 Español</a> | 🇫🇷 <b>Français</b> | <a href="README_ita.md">🇮🇹 Italiano</a> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 简体中文</a> | <a href="README_jpn.md">🇯🇵 日本語</a> | <a href="README_por.md">🇵🇹 Português</a></p>

### 🛡️ Technicien IA Local à Permissions Contrôlées par Politique

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Language-Python%203.11%2B-blue.svg" alt="Language">
  <img src="https://img.shields.io/badge/Core-stdlib%20only-brightgreen.svg" alt="Core">
  <img src="https://img.shields.io/badge/Phase-1%2C%203%20%26%204%20of%206%20complete-367BF5.svg" alt="Phase">
  <img src="https://img.shields.io/badge/Tests-546%20passing-2ea44f.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.2.7-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-0F6CBD.svg" alt="Maturity">
</p>

---

**Vérification d'honnêteté - ce qui fonctionne réellement aujourd'hui :** la politique de niveaux de risque (`policy/risk_levels.py`), la liste fixe d'outils autorisés (`policy/tool_matrix.py`), les cinq validateurs de contrat (`contracts.py` + `contracts/*.schema.json`), la frontière de défense contre l'injection (`knowledge/trust.py`, `knowledge/redaction.py`), l'index de connaissance TF-IDF local (`knowledge/index.py`, Phase 1), les 10 outils OBSERVE déclarés avec un gestionnaire réel (`orchestrator/dispatch.py` + `orchestrator/allowlist.py` : `service.status`, `storage.usage`, `network.port_status`, `network.connectivity`, `system.temperature`, `manifest.read`, `logs.read`, `process.list`, `update.pending`, `knowledge.search`), la construction réelle d'`EvidenceBundle`/`MaintenanceProposal` (`escalation/evidence.py`, `escalation/proposal.py`, Phase 4), et une vraie CLI sur tout ce qui précède (`tools list`/`tools call`/`escalation evidence`/`escalation propose`, première tranche de la Phase 5) sont testés (546 tests plus 149 sous-tests passants entre `tests/unit/` et `tests/adversarial/`) - les Phases 1, 3 et 4 sont complètes, la Phase 5 est démarrée. `update.pending` nécessite la dépendance optionnelle `hydra-umc-updater` (extra `update-check`) pour vérifier GitHub réellement, et se dégrade honnêtement (`available: false`) sans elle. Aucun modèle n'est intégré (l'assistant optionnel se connecte à un point de terminaison de chat configuré et n'écrit que des conseils) et il n'y a aucune intégration avec HYDRA-UMC-SERVER nulle part dans ce dépôt, et rien dans ce code ne peut encore agir sur un `MaintenanceProposal` - le reste de la Phase 5 (l'API intégrée à HYDRA-UMC-SERVER, et la voix), de la feuille de route ci-dessous restent entièrement aspirationnelles, sans aucun code derrière. Voir `CHANGELOG.md` pour ce qui a été livré exactement jusqu'à présent.

**Résultats signés.** Un `ToolResult` nomme désormais l'`tool` qui l'a produit et, quand une clé locale est configurée (`HYDRA_UMC_LOCAL_TECHNICIAN_RESULT_KEY`, ou `..._FILE` désignant un fichier, de 16 caractères ou plus, hors du dépôt), porte une `signature` : HMAC-SHA256 du JSON canonique de tout le résultat. La construction d'un lot de preuves refuse alors un résultat non signé, falsifié ou présenté pour un autre outil ; sans clé rien n'est signé et rien n'est refusé, comme avant. Les deux champs sont optionnels dans le contrat, les résultats antérieurs restent donc valides.

**Outils optionnels, fermés par défaut.** `journal.read` (le journal systemd d'une unité de la liste autorisée) et `server.metrics` (les échantillons numériques d'un point de métriques de la liste autorisée) sont refusés, avant toute lecture, tant que le fichier de configuration ne les active pas (`tools.journalRead.enabled`, `tools.serverMetrics.enabled`) ; ils ne font pas partie des dix ci-dessus.

---

> **État de la sûreté et de la cybersécurité :** cet écosystème n'est pas un système de sécurité certifié. Il n'existe pas encore de chaîne d'E-STOP matérielle, ni de limites ou de verrouillages imposés par le firmware; des commandes de mouvement n'ont déplacé de vraies machines que sur une imprimante 3D et une machine de placement (pick and place), pas sur une CNC ni un laser, et aucun arrêt ici n'est une fonction de sécurité ; les images de firmware sont contrôlées par CRC-32 et une signature Ed25519, et une compilation de version refuse les clés de développement publiées (les chargeurs d'URTC derrière le relais n'utilisent plus de clé partagée : la carte principale vérifie un enregistrement Ed25519 contre une table de clés publiques, et une carte d'extension n'installe une image que si la carte principale lui a confirmé cette image exacte) ; TLS et TLS mutuel sont optionnels et désactivés par défaut ; aucune carte propre n'a encore été assemblée ni testée. Lisez la [base de sécurité](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md) et le [modèle de menaces](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md) avant de vous fier à une affirmation d'ici pour la sécurité d'une personne.

---

## 📋 En un coup d'œil

| | |
|---|---|
| Version | `0.2.7` |
| Maturité | Fonctionnel |
| Tests | 546 (`python -m pytest -q tests`) |
| Technologie | Python 3.11+ / JSON Schema / HailoRT GenAI (optional, later phase) / systemd (cm5 role, Linux only) |
| Cible | Le Raspberry Pi CM5 d'une cellule HYDRA-UMC |
| Sur matériel réel | Simulé seulement : testé avec des émulateurs, des doubles de test ou des simulateurs ; aucune exécution sur du matériel réel n'est consignée pour cette version |

**Aller à :** [Présentation](#-présentation) · [Architecture](#-architecture) · [Démarrage rapide](#-démarrage-rapide) · [Tests](#-tests) · [Structure du dépôt](#-structure-du-dépôt) · [Projets liés](#-projets-liés)

## 🚦 État du projet

Chaque ligne est une partie de ce dépôt et le feu dit où elle en est aujourd'hui. Elle est écrite d'après ce que le dépôt peut montrer (tests, compilations, exécutions), pas d'après ce qui est prévu.

🟢 Fait et vérifié · 🟡 Fonctionne, avec des limites connues · 🟠 À moitié fait ou pas encore vérifié · 🔴 Pas fait ou ne fonctionne pas

| Domaine | État | Ce que cela veut dire ici |
|---|---|---|
| Logiciel | 🟡 | Fonctionne pour son usage principal ; la vérification d'honnêteté de ce README liste ce qui manque encore |
| Tests | 🟢 | 546 tests automatiques, exécutés à chaque modification |
| Matériel réel | 🟠 | Simulé seulement : testé avec des émulateurs, des doubles de test ou des simulateurs ; aucune exécution sur du matériel réel n'est consignée pour cette version |
| Interface et protocoles | 🟡 | Les routes ou les messages proposés sont documentés et testés avec un client ; tous les clients ne les ont pas encore utilisés |
| Intégration | 🟠 | Ses messages et ses routes sont vérifiés par rapport aux contrats partagés du SDK ; il n'a pas fonctionné avec l'équipement réel |
| Sécurité | 🟡 | Le contrôle d'accès, les limites d'entrée ou les signatures sont implémentés et testés sur un ordinateur ; personne hors du projet ne les a relus |
| Déploiement | 🟠 | Un installeur existe ; il n'a pas encore été exécuté comme service sur le banc d'essai CM5 |
| Exploitation | 🟠 | Il écrit des journaux ; il n'a pas encore de point de métriques ni de santé |
| Documentation | 🟢 | README en huit langues, vérifié par rapport au manifeste à chaque modification |

## 🎯 Présentation

HYDRA-UMC-LOCAL-TECHNICIAN est une IA locale spécialisée pour
l'écosystème HYDRA-UMC lui-même : elle observe, explique, diagnostique et
propose la maintenance des services et nœuds de l'écosystème - elle
n'entraîne jamais un nouveau modèle de fondation, et n'agit jamais en
générant du texte. Sa plateforme cible est la CM5, utilisant
l'accélérateur Hailo-10H une fois installé, mais la Phase 0 n'a besoin ni
de l'un ni de l'autre : tout dans cette livraison est du Python pur
validant des données pures.

**Principe non négociable :** l'IA n'obtient jamais d'autorité en
générant une réponse. La politique, les permissions et la confirmation
humaine décident de chaque action réelle - jamais les mots du modèle
lui-même.

Cette livraison apporte huit pièces réelles et utiles de manière
indépendante :

1. **Politique de niveaux de risque** (`policy/risk_levels.py`) - six
   niveaux ordonnés, de `INFORM` à `PHYSICAL_ACTION`, chacun avec une
   politique réelle et testée (peut-il lire un outil, peut-il muter,
   requiert-il une confirmation, est-il implémenté). Les deux niveaux
   supérieurs sont déclarés uniquement pour la complétude du contrat -
   véritablement non implémentés nulle part dans ce code.
2. **Matrice d'outils** (`policy/tool_matrix.py`) - une liste blanche
   fixe de dix noms d'outils réels de niveau `OBSERVE`. Un nom d'outil
   absent de ce dictionnaire ne peut jamais être appelé, point final - les
   10 sont déjà connectés à un gestionnaire réel (voir les points 5 et 6
   ci-dessous).
3. **Contrats réels** (`contracts/*.schema.json` + `contracts.py`) -
   `ToolRequest`, `ToolResult`, `MaintenanceProposal`, `EvidenceBundle`
   et `PatchVerificationReport`, chacun avec un fichier JSON Schema
   normatif et un validateur Python équivalent, stdlib uniquement, copié
   depuis celui-ci champ par champ.
4. **Frontière de défense contre l'injection** (`knowledge/trust.py` +
   `knowledge/redaction.py`) - le contenu non fiable (un README, une
   ligne de log, un message de commit) est toujours enveloppé comme
   `UntrustedText`, un type sans aucune méthode pouvant jamais produire
   un appel d'outil. La seule façon réelle de construire un `ToolRequest`
   prend des champs déjà typés et déjà séparés, et refuse tout nom
   d'outil non enregistré ou non implémenté avant même que l'objet
   n'existe.
5. **Orchestrateur d'outils** (`orchestrator/dispatch.py` +
   `orchestrator/allowlist.py`, Phase 3) - `dispatch_tool_request()`
   exécute réellement un `ToolRequest` déjà validé et retourne un
   `ToolResult` réel : `service.status` (`systemctl is-active` réel),
   `storage.usage` (`shutil.disk_usage`), `network.port_status` (une
   vraie sonde de socket), `network.connectivity` (une vraie requête
   HTTP GET rapportant le code de statut réel du point de terminaison -
   une vérification véritablement distincte de `network.port_status`,
   la même distinction réelle que trace le propre `inventory.py` de
   HYDRA-UMC-OPS-AGENT entre une simple connexion TCP et un vrai GET de
   santé), `system.temperature` (le vrai chemin sysfs de la zone
   thermique Linux), `manifest.read` (une vraie lecture de
   `hydra-umc.project.json`), `logs.read` (une queue bornée et
   occultée d'un fichier de log sur liste blanche), `process.list` (une
   correspondance de sous-chaîne réelle et sur liste blanche contre
   `/proc/<pid>/cmdline`), et `update.pending` (réutilise la vraie
   découverte GitHub et la comparaison de versions de
   HYDRA-UMC-UPDATER, dépendance optionnelle). Aucun d'entre eux
   n'accepte directement un chemin/hôte/port/URL/nom d'unité/motif brut
   - seulement un nom symbolique court résolu via un
   `OrchestratorConfig` fixe, si bien que le texte d'un document
   empoisonné ne peut jamais nommer une cible réelle arbitraire, mais
   seulement un nom déjà sur liste blanche.
   Ce qu'un gestionnaire renvoie est borné et expurgé à la frontière : la ligne de commande d'un processus, un extrait de connaissance et les lignes de journal d'un paquet de preuves passent par la même expurgation des secrets que `logs.read`, `manifest.read` ne renvoie que quatre courtes chaînes, et `network.connectivity` signale une redirection au lieu de la suivre.
6. **Index de connaissance récupérable** (`knowledge/index.py`, Phase 1)
   - un vrai moteur de recherche TF-IDF local
   (tokenize/build_index/search), porté sans changement depuis le
   `index.py` déjà testé de HYDRA-UMC-DOCS-QA, plus une nouvelle
   ingestion bornée pour les sources Markdown (fragments scindés par
   titre) et JSON (un fichier entier par fragment - un manifeste ou un
   schéma de contrat n'est jamais utilement scindé au milieu d'un
   objet). Connecté comme dixième outil, `knowledge.search`, via le
   nouveau `resolve_knowledge_source()` de
   `orchestrator/allowlist.py` : l'appelant ne peut nommer qu'une
   source symbolique déjà sur liste blanche, jamais un chemin brut, et
   chaque correspondance réelle retournée reste enveloppée comme
   `UntrustedText` avant de quitter le gestionnaire. Le parcours
   lui-même est borné (nombre de fichiers, taille par fichier) même
   pour une racine légitimement sur liste blanche - jamais aveugle,
   jamais tout le disque.
7. **Escalade : preuves et propositions** (`escalation/`, Phase 4) -
   `evidence.assemble_evidence_bundle()` transforme un lot réel de
   `ToolResult` déjà exécutés et déjà validés en un `EvidenceBundle` réel,
   selon le même schéma que le `incident.py` de HYDRA-UMC-OPS-AGENT :
   dérivation pure à partir de données déjà observées, jamais un appel à
   l'IA. `proposal.propose_maintenance()` est un constructeur/validateur
   réel pour `MaintenanceProposal` - délibérément PAS un générateur,
   puisqu'aucun moteur d'inférence n'existe encore et que le principe non
   négociable de ce projet exclut de fabriquer un diagnostic. Aujourd'hui
   seul un opérateur humain fournit `diagnosis`/`steps`/`rollback` ; la
   seule vraie garantie que ce module ajoute est que chaque entrée de
   `citedEvidence` doit correspondre littéralement au champ `evidence`
   d'un résultat d'outil réellement observé, sinon la proposition est
   purement et simplement refusée. `confirmationRequired` n'est jamais
   réglable par l'appelant - c'est toujours exactement ce que la
   politique de `policy/risk_levels.py` dit déjà pour le risque déclaré
   de la proposition. Rien dans ce code ne peut encore agir sur un
   `MaintenanceProposal`.
8. **Surface CLI** (`cli.py`, première vraie tranche de la Phase 5) -
   `tools list`/`tools call` et `escalation evidence`/`escalation
   propose` donnent pour la première fois à chaque pièce ci-dessus une
   vraie ligne de commande (jusqu'ici, chacune n'était accessible que
   depuis un test). N'ajoute aucune autorité propre : `tools call`
   construit un `ToolRequest` via le même `build_tool_request_from_model_output()`
   que chaque test appelle déjà et l'exécute via le même
   `dispatch_tool_request()` - n'atteint toujours qu'un outil de niveau
   OBSERVE, puisque rien au-dessus d'OBSERVE n'est implémenté nulle part
   dans ce code. `--config` charge un vrai `OrchestratorConfig` depuis un
   fichier JSON (ou retombe sur `default_config()`) ; il n'y a toujours
   aucun moyen de nommer un chemin/hôte/port brut directement sur la
   ligne de commande.

```
$ hydra-umc-local-technician contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
VALID: tests/fixtures/tool_request.valid.json (ToolRequest)

$ hydra-umc-local-technician contracts validate tests/fixtures/tool_request.invalid.json --contract ToolRequest
INVALID: tests/fixtures/tool_request.invalid.json (ToolRequest): ...
```

Il n'y a pas d'invocation par défaut/sans argument ni d'interface
graphique dans cette livraison - voir
[docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md) pour la surface de
commandes réelle et complète.

## 🧩 Rôle dans HYDRA-UMC

**HYDRA-UMC-LOCAL-TECHNICIAN** est l'assistant de maintenance local de l'écosystème : il observe, explique et propose, et le texte d'un modèle n'est jamais une autorité pour agir. Ses outils sont autorisés et en lecture seule, et ce qu'il trouve est remis à des personnes ou à `HYDRA-UMC-OPS-AGENT` sous forme de preuves et de propositions.

> **Plateforme :** là où ce README dit CM5, il s'agit du banc pilote qui fonctionne aujourd'hui ; la plateforme visée par HYDRA-UMC est un NVIDIA Jetson Orin NX 16 Go, une conception ni construite ni testée.

## 🏛️ Architecture

<p align="center">
  <img src="images/architecture.svg" alt="HYDRA-UMC-LOCAL-TECHNICIAN architecture" width="100%">
</p>

### ARCHITECTURE ET DÉCISIONS DE CONCEPTION

- **L'IA n'obtient jamais d'autorité en générant une réponse.** Chaque
  décision de conception de cette livraison existe pour protéger ce seul
  principe - voir [docs/SECURITY_MODEL.md](docs/SECURITY_MODEL.md) pour
  le modèle complet.
- **Un outil doit être enregistré avant de pouvoir jamais être appelé.**
  `TOOL_MATRIX` de `policy/tool_matrix.py` est la liste complète et
  fixe ; que `lookup_tool()` retourne `None` est un refus inconditionnel,
  jamais un cas où deviner un niveau de risque par défaut.
- **Le contenu non fiable ne peut jamais devenir une commande.** La
  défense est architecturale (un type sans aucune méthode produisant un
  outil), pas un filtre qui tente de reconnaître un texte "ressemblant à
  une instruction" - un jeu perdu d'avance contre une injection de prompt
  déterminée. Voir `tests/adversarial/test_injection_defense.py`, le
  critère de sortie littéral de la Phase 0 elle-même.
- **La source normative d'un contrat est son fichier JSON Schema.** Les
  listes de champs et validateurs de `contracts.py` sont copiés depuis
  `contracts/*.schema.json`, champ par champ, suivant la même convention
  que `validation.py` de HYDRA-UMC-SDK - pas une seconde source de
  vérité indépendante.
- **La rédaction des secrets est une copie partagée.** `knowledge/redaction.py` est la rédaction tenue par HYDRA-UMC-SDK (`tools/canonical/redaction.py`), identique à celle de l'agent d'exploitation et vérifiée avec les mêmes cas communs (`tests/redaction_vectors.json`).
- **Chaque requête d'outil peut être auditée.** Avec `--audit-log CHEMIN` (ou `HYDRA_UMC_LOCAL_TECHNICIAN_AUDIT_LOG`, ou `auditLog` dans le fichier de configuration), chaque requête est écrite dans un journal JSONL en ajout seul avant son exécution et son résultat après, expurgé, chaque ligne chaînée à la précédente par son SHA-256 et tournée selon la taille. Une requête qui ne peut pas être enregistrée n'est pas exécutée ; `audit-verify CHEMIN` vérifie la chaîne. Désactivé par défaut.
- **`PRIVILEGED_CHANGE` et `PHYSICAL_ACTION` restent non implémentés.**
  Une porte délibérée et permanente jusqu'à ce qu'existent une
  conception dédiée, un chemin d'autorisation séparé et, pour l'action
  physique, de réels verrouillages - pas un oubli à compléter plus tard.
- **La récupération de connaissance est bornée et sur liste blanche,
  jamais aveugle.** `knowledge.search` n'indexe qu'une seule racine
  déjà sur liste blanche (`resolve_knowledge_source()` de
  `orchestrator/allowlist.py`), et le parcours lui-même est borné par
  une vraie limite de nombre de fichiers et de taille par fichier -
  "jamais entraîné aveuglément sur tout le disque" reste vrai même pour
  une racine qu'un opérateur a déjà jugée sûre.
- **Cette livraison ne fait que déclarer, récupérer et valider - elle
  n'agit pas encore.** Aucun moteur d'inférence, aucune exécution réelle
  d'outil au-delà d'OBSERVE, et aucune intégration avec
  HYDRA-UMC-SERVER n'existent nulle part dans ce dépôt pour l'instant.

## 🖼️ Captures d'écran

Capturées sur un banc d'essai avec des données d'exemple fictives et sans installation réelle derrière.

<p align="center">
  <img src="images/screenshots/tools.png" alt="Outils" width="100%">
</p>

<p align="center"><em>Les outils enregistrés, chacun avec son niveau de risque.</em></p>

<p align="center">
  <img src="images/screenshots/tool-results.png" alt="Résultats des outils" width="100%">
</p>

<p align="center"><em>Ce que les outils ont observé, avec la preuve de chaque résultat.</em></p>

<p align="center">
  <img src="images/screenshots/proposals.png" alt="Proposition de maintenance" width="100%">
</p>

<p align="center"><em>Une proposition de maintenance avec ses preuves, étapes, vérifications et retour arrière ; une personne la confirme.</em></p>

## 🚀 Démarrage rapide

Nécessite Python 3.11 ou plus récent.

```bash
./build.sh  # Linux, macOS (build.bat on Windows)
./run.sh contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
./run.sh --version
```

## 🧪 Tests

546 tests automatiques s'exécutent avec `python -m pytest -q tests`. Ils n'ont besoin ni de matériel ni de rien en dehors de cette machine.

La CI exécute `HYDRA_UMC_CI=1 python tools/ci_validate.py`, qui vérifie le manifeste, les documents, les huit README et les images.

## 🏗️ Compilation et publication

```bash
chmod +x build.sh   # une seule fois
./build.sh          # crée .venv, pip install -e ".[dev]", vérification + tests
./run.sh contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
./run.sh --version
```

Sous Windows : `build.bat`, puis `run.bat contracts validate ...` /
`run.bat --version`. `build-test.sh`/`.bat` effectue la même vérification
de syntaxe Python non mutante que le propre workflow CI de ce projet,
sans toucher à la version du projet ni au CHANGELOG - elle n'exécute PAS
la suite de tests ; exécutez `./build.sh`/`build.bat` (ou `pytest tests/`
directement) pour la suite de tests locale complète.

**Dépannage**

- `contracts validate` sort avec le code `1` et `INVALID: ...` : lisez le
  message - il nomme le champ exact et la raison, pas seulement que
  quelque chose a échoué. Consultez
  [docs/CONTRACTS.md](docs/CONTRACTS.md) pour la forme réelle attendue
  de chacun des cinq contrats.
- Un test dans `tests/adversarial/` échoue : c'est le critère de sortie
  littéral de la Phase 0 elle-même - traitez tout échec là comme une
  vraie régression de la frontière de défense contre l'injection, jamais
  comme un test à assouplir.

## 📂 Structure du dépôt

<p align="center">
  <img src="images/repository-structure.svg" alt="Repository structure of HYDRA-UMC-LOCAL-TECHNICIAN" width="100%">
</p>

<details>
<summary>Version texte de l'arborescence</summary>

```text
HYDRA-UMC-LOCAL-TECHNICIAN/
├── src/hydra_umc_local_technician/   code source
│   ├── policy/                       matrice d'outils, niveaux de risque, mode d'exécution
│   ├── knowledge/                    index, niveaux de confiance, masquage
│   ├── orchestrator/                 Phase 3 + Phase 1 - les 10 vrais gestionnaires d'outils OBSERVE, complet
│   ├── escalation/                   Phase 4 - assemblage réel d'EvidenceBundle + construction de MaintenanceProposal, complet
│   ├── contracts.py                  Validateur réel, stdlib uniquement, pour les cinq contrats minimaux
│   ├── cli.py                        Phase 5 - contracts validate, tools list/call, escalation evidence/propose, --version, serve
│   ├── assistant.py                  assistant ouvert optionnel : n'importe quel point de chat, conseils seulement
│   ├── webapi.py                     API locale en lecture seule : GET uniquement, loopback par défaut, jeton hors loopback, masquée et bornée
│   └── webui/                        l'interface hors ligne d'une seule page : index.html, app.js, app.css et i18n/ en huit langues
├── contracts/                        Fichiers JSON Schema normatifs (draft 2020-12) pour les cinq contrats
├── tests/                            tests automatiques
├── configs/                          configuration d'exemple et runbooks
├── docs/                             documents du projet
├── tools/                            outils du projet et vérifications de la CI
├── images/                           Bannière et captures du README
├── .github/                          workflow de CI et modèles de tickets
├── build.sh / build.bat              venv + installation éditable + vérification + tests
├── run.sh / run.bat                  Transmet une commande CLI réelle
├── bump_version.py                   Incrément de version type compteur kilométrique (exécuté seulement par la commande `bump` explicite)
├── bump_manifest_version.py          Synchronise la version de hydra-umc.project.json avec la native (--sync)
├── CHANGELOG.md                      ce qui a changé à chaque version
├── build-test.sh                     vérification de build sans modification
├── hydra-umc.project.json            manifeste : version, maturité, famille
├── pyproject.toml                    métadonnées du paquet
└── test.sh                           lance les tests
```

</details>

## 🗺️ Feuille de route et limites connues

**Limites connues aujourd'hui**

Cette version apporte la Phase 0, la Phase 1, la Phase 3 et la Phase 4. Ce qui reste, dans l'ordre des
phases :

- **Phase 1 - Connaissance récupérable (complète).** Un index local et
  versionné de documentation, manifestes, contrats et runbooks approuvés
  - jamais entraîné aveuglément sur tout le disque. `knowledge/index.py`
  porte sans changement la recherche TF-IDF déjà testée de
  HYDRA-UMC-DOCS-QA et ajoute une ingestion bornée et sur liste blanche
  pour les sources Markdown et JSON, connectée comme dixième outil de
  niveau OBSERVE, `knowledge.search`.
- **Phase 2 - Assistant ouvert (démarrée : la connexion, pas un modèle).** Un assistant optionnel (`assistant.py`, `assistant ask`) envoie un lot de preuves vérifié et expurgé, ou un fichier texte, à n'importe quel point de terminaison de chat compatible OpenAI et affiche un conseil pour une personne. Le code ne nomme ni ne recommande aucun modèle : l'adresse, le nom du modèle, la clé, les limites et le prompt système sont des réglages du fichier de configuration. Il est fermé par défaut, n'interroge qu'une adresse de bouclage sauf si le propriétaire l'ouvre, ne suit jamais une redirection, expurge ce qu'il envoie et ce qu'il reçoit, et son texte n'est jamais une proposition, une étape ni une approbation. Exécuter un petit modèle sur l'accélérateur Hailo-10H reste ouvert jusqu'à la vérification de la compatibilité réelle sur le matériel.
- **Phase 3 - Orchestrateur d'outils (complète : 9 sur 9 déclarés).** Code
  déterministe connectant tous les gestionnaires réels d'outils de
  niveau `OBSERVE` à `TOOL_MATRIX`, avec la politique appliquée à chaque
  appel. `service.status`, `storage.usage`, `network.port_status`,
  `network.connectivity`, `system.temperature`, `manifest.read`, `logs.read`, `process.list` et `update.pending` sont
  déjà réels (`orchestrator/dispatch.py`).
- **Phase 4 - Propositions et preuves (complète).** Construction réelle de
  `MaintenanceProposal` et `EvidenceBundle` (`escalation/`), escaladant
  vers le futur rôle de Developer Node de HYDRA-UMC-DEV-SERVER.
  `evidence.assemble_evidence_bundle()` dérive un paquet réel à partir de
  `ToolResult` déjà observés ; `proposal.propose_maintenance()` valide et
  fonde une proposition fournie par un humain contre des preuves
  réelles - elle ne la génère jamais, puisqu'aucun moteur d'inférence
  n'existe encore. Rien dans ce code ne peut encore agir sur un
  `MaintenanceProposal`.
- **Phase 5 - Interface utilisateur (démarrée : la tranche CLI).** Une
  API locale intégrée dans HYDRA-UMC-SERVER/Studio, puis une CLI, puis
  la voix - sans jamais
  contourner les limites de politique et de confirmation déjà établies
  par la Phase 0. La tranche CLI est réelle dès maintenant : `tools
  list`/`tools call` et `escalation evidence`/`escalation propose`
  (`cli.py`) atteignent chaque pièce réelle ci-dessus via le même code
  déjà testé et déjà soumis à la politique, délibérément limité à ce qui
  vit dans ce seul dépôt. L'API intégrée à HYDRA-UMC-SERVER et la voix
  restent un travail séparé, entre dépôts, pour une livraison future.

- **Phase 5 - API locale en lecture seule et page web (deuxième tranche).** `serve` (`webapi.py`, `webui/`) montre ce que le technicien a déjà produit : le registre des outils, les fichiers ToolResult, EvidenceBundle et MaintenanceProposal d'un répertoire de données, les manifestes des projets et l'index des documents des sources de connaissance autorisées. Elle ne répond qu'à GET (toute autre méthode reçoit 405), écoute sur `127.0.0.1` sauf indication contraire et exige alors un jeton bearer d'au moins 24 caractères, trouve les éléments en listant ses dossiers (jamais en joignant un chemin de la requête), masque chaque réponse comme le fait la CLI et borne toutes les tailles. La page unique n'a besoin de rien d'internet et existe en anglais, espagnol, allemand, français, italien, japonais, chinois et portugais du Portugal. Voir [docs/WEB_API.md](docs/WEB_API.md).

Le reste de la Phase 5 n'existe pas encore dans ce dépôt - voir
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) pour ce que chaque phase restante
inclut et exclut explicitement, et
[docs/SECURITY_MODEL.md](docs/SECURITY_MODEL.md) pour les invariants de
sécurité que chaque phase doit continuer à respecter.

## 🌍 Langues

Ce README et les documents du dépôt existent en huit langues : anglais, espagnol, allemand, français, italien, japonais, chinois et portugais (Portugal). Ils sont écrits ensemble et la CI vérifie que les huit fichiers ont les mêmes sections et les mêmes liens. Ce dépôt n'a ni écran ni catalogue de messages propre, il n'y a donc aucune chaîne d'interface à traduire.

## 🔗 Projets liés

Ce projet fait partie de l'écosystème robotique HYDRA-UMC du même auteur (JuanenRac / Electro Hobby 3D). Bon à savoir, car une demande pourrait en réalité concerner l'un de ceux-ci plutôt que ce dépôt.

**Directement Liés**
- **[HYDRA-UMC-COGNITIVE-NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)** — le hub d'intégration du pipeline cognitif Hailo-10 sur lequel tournera le futur moteur d'inférence de ce technicien.
- **[HYDRA-UMC-OPS-AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)** — propriétaire du cycle de vie des incidents de maintenance (preuve, diagnostic, changement approuvé par un humain, déploiement canari, vérification) ; le propre `knowledge/redaction.py` de ce technicien est un portage direct de son `log_redaction.py` déjà testé, et une phase future escalade de vrais paquets de preuves vers lui, sans jamais contourner son propre flux d'approbation.
- **[HYDRA-UMC-DEV-SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)** — le futur Developer Node vers lequel une phase ultérieure enverra un `EvidenceBundle` réel pour étude, test et préparation d'un correctif révisé - jamais un canal de correction direct et automatique.
- **[HYDRA-UMC-SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)** — définira les contrats partagés et versionnés avec lesquels les propres `contracts/*.schema.json` locaux de ce projet sont destinés à se réconcilier, une fois qu'ils y existeront aussi.
- **[HYDRA-UMC-SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)** — le futur point d'entrée authentifié qui hébergera le propre endpoint, les sessions, les rôles et la piste d'audit de ce technicien.

**Également Dans l'Écosystème**

*Cœur Matériel et Plateforme*
- **[HYDRA-UMC](https://github.com/JuanenRac/HYDRA-UMC)** — la conception de la carte mère du bras robotique : hôte NVIDIA Jetson Orin NX + STM32H757 double cœur (la CM5 reste le banc pilote), destinée à coordonner jusqu'à 8 bras-outils via CAN-OTA/SPI-OTA (firmware à un stade précoce ; aucune carte assemblée pour l'instant).
- **[HYDRA-UMC-OS](https://github.com/JuanenRac/HYDRA-UMC-OS)** — couche produit reproductible Raspberry Pi OS pour la CM5 : agent en lecture seule, config/profils validés, provisionnement WiFi au premier contact.

*Backend Principal et Clients*
- **[HYDRA-UMC-STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)** — tableau de bord de contrôle web avec visualisation 3D multi-robot en temps réel.
- **[HYDRA-UMC-SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)** — centre de commande de bureau (PySide6) pour plusieurs serveurs à la fois.
- **[HYDRA-UMC-ANDROID-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)** — application de contrôle Android native avec connexion biométrique et compagnon Wear OS apparié.
- **[HYDRA-UMC-IOS-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)** — application de contrôle iOS/iPadOS (SwiftUI) avec synchronisation WebSocket en temps réel.
- **[HYDRA-UMC-DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)** — interface tactile native pour l'écran DSI embarqué de 7", intégrée directement sur la CM5.
- **[HYDRA-UMC-EDITOR-URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)** — créateur/éditeur graphique de bureau pour URDF qui pousse les modèles terminés vers le catalogue de STUDIO.
- **[HYDRA-UMC-EDITOR-STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)** — éditeur de bureau de modèles STL, transformant/remplaçant/retirant/ajoutant de vraies pièces dans le même catalogue de modèles qu'édite aussi HYDRA-UMC-EDITOR-URDF.
- **[HYDRA-UMC-BRIDGE-AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)** — frontière de coordination pour les flottes AGV/AMR via un éditeur MQTT VDA 5050 (testé uniquement contre une flotte émulée).
- **[HYDRA-UMC-BRIDGE-CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)** — coordinateur haut niveau pour cellules CNC avec accès au statut/octets de contrôle GRBL (testé uniquement contre un émulateur).
- **[HYDRA-UMC-BRIDGE-DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)** — frontière de coordination pour droïdes à pattes/humanoïdes, avec un émetteur de commandes Boston Dynamics Spot (testé uniquement contre un émulateur).
- **[HYDRA-UMC-BRIDGE-LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)** — coordinateur de cellules laser lisant 3 signaux GPIO de clé/enceinte/verrouillage (testé uniquement contre une puce simulée ; il ne peut ni armer ni tirer un laser).
- **[HYDRA-UMC-BRIDGE-OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)** — coordinateur sûr haut niveau du flux de cartes pour pick-and-place OpenPnP.
- **[HYDRA-UMC-BRIDGE-PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)** — frontière de coordination sûre pour imprimantes 3D Moonraker/Klipper, avec des commandes de tâche réellement contrôlées.
- **[HYDRA-UMC-BRIDGE-ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)** — coordinateur avec un transport ROS 2 rclpy à importation paresseuse (pas encore exécuté contre une installation ROS 2).
- **[HYDRA-UMC-BRIDGE-UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)** — frontière de coordination pour UAV équipés de caméra, avec un émetteur de commandes MAVLink (testé uniquement contre un émulateur).

*Plateforme d'Outils URTC*
- **[URTC](https://github.com/JuanenRac/URTC)** — firmware pour la carte physique Universal Robot Tool Controller, 25+ profils d'outils via bus CAN.
- **[URTC-FLASHER](https://github.com/JuanenRac/URTC-FLASHER)** — outil graphique de bureau pour flasher les cartes URTC, CAN-OTA plus SWD/JTAG puce complète.
- **[URTC-TESTER](https://github.com/JuanenRac/URTC-TESTER)** — outil de diagnostic CAN en direct de bureau pour cartes URTC, un panneau par profil d'outil.
- **[URTC-WEB-STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)** — alternative navigateur à URTC-TESTER via la Web Serial API, sans installation locale.
- **[URTC-GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)** — passerelle devant le bus CAN d'URTC : liste d'identifiants autorisés, limite de débit et clé de session ; logiciel testé sur ordinateur, pas encore sur un bus réel.

*Nœud de Vision IA (Hailo-8)*
- **[HYDRA-UMC-VISION-NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)** — hub d'intégration du pipeline de vision Hailo-8, avec une vérification réelle de disponibilité matérielle par étape.
- **[HYDRA-UMC-DETECTION-HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)** — registre réel de modèles compilés avec vérification de chargement sûr par architecture/checksum Hailo.
- **[HYDRA-UMC-VISION-STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)** — pipeline GStreamer réel + générateur de config MediaMTX avec une véritable frontière d'intégration HailoRT.
- **[HYDRA-UMC-VISUAL-SERVOING-API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)** — loi de correction Position-Based Visual Servoing avec autorisation conditionnée à l'état de zone ; pas encore d'estimation de pose par caméra.
- **[HYDRA-UMC-SAFETY-ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)** — logique v0 de violation de zone, de fraîcheur de calibration et de demande d'E-STOP qui lit les positions d'objets dans un fichier ; aucun détecteur ne l'alimente et aucun E-STOP physique n'y est encore relié.

*Nœud Cognitif IA (Hailo-10)*
- **[HYDRA-UMC-VLA-ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)** — encodage/décodage réel de jetons d'action et génération de trajectoire pour un modèle Vision-Langage-Action.
- **[HYDRA-UMC-VOICE-UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)** — interface vocale réelle (VAD + analyseur d'intention) avec un relais Watch limité et confirmé.
- **[HYDRA-UMC-SEMANTIC-PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)** — décomposition de tâches réelle basée sur des règles et récupération sémantique d'erreurs sur les codes d'erreur MCU.
- **[HYDRA-UMC-DOCS-QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA)** — recherche documentaire réelle TF-IDF stdlib uniquement sur la propre documentation Markdown de cet écosystème.

*Orchestration et Essaim*
- **[HYDRA-UMC-ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)** — hub d'intégration avec un contrat réel de rapport de santé gRPC/Protobuf et machine à états de mission.
- **[HYDRA-UMC-JOB-DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)** — file d'attente de tâches réelle basée sur la priorité avec déduplication, via une véritable API HTTP.
- **[HYDRA-UMC-NODE-HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)** — surveillant réel de santé de flotte basé sur gRPC, avec son propre retry/backoff et détection de non-concordance d'identité.
- **[HYDRA-UMC-PATH-PLANNER-3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)** — planificateur de trajectoire 3D réel basé sur RRT avec validation réelle de collision obstacles/espace de travail.
- **[HYDRA-UMC-SWARM-SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)** — synchronisation d'état CRDT LWW-Element-Map réelle, testée par propriétés pour la convergence multi-cellule.

*Jumeau Numérique et Simulation*
- **[HYDRA-UMC-TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)** — hub d'intégration du moteur de jumeau numérique, avec un contrat réel de synchronisation de compatibilité de versions.
- **[HYDRA-UMC-HIL-BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)** — routeur hardware-in-the-loop avec un verrouillage logiciel de collision entre simulation et matériel réel (testé sans matériel réel).
- **[HYDRA-UMC-PHYSICS-REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)** — cinématique directe réelle et validation des limites d'articulation sur un sous-ensemble URDF réel.
- **[HYDRA-UMC-SYNTHETIC-DATA-GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)** — générateur procédural réel de scènes 2D avec export d'annotations YOLO/COCO.

*Données et Analytique*
- **[HYDRA-UMC-DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)** — entrepôt réel de séries temporelles avec sqlite3 et une véritable API HTTP d'ingestion/requête.
- **[HYDRA-UMC-ANOMALY-DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)** — détecteur d'anomalies réel par FFT + ligne de base statistique, avec surveillance de dérive.
- **[HYDRA-UMC-PRODUCTION-REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)** — calcul réel OEE/disponibilité sur l'historique DATALAKE, avec export CSV reproductible.
- **[HYDRA-UMC-TELEMETRY-COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)** — pipeline réel d'ingestion CAN/WebSocket vers DATALAKE, avec déduplication de séquence.

*Passerelle Industrielle*
- **[HYDRA-UMC-GATEWAY-INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)** — hub d'intégration reliant aux protocoles industriels, avec une véritable couche de liste blanche de commandes/backpressure.
- **[HYDRA-UMC-OPCUA-SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)** — espace d'adressage OPC-UA réel, vérifié avec une véritable session client de protocole binaire.
- **[HYDRA-UMC-MQTT-BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)** — broker MQTT réel avec authentification par client optionnelle et ACL de topics.
- **[HYDRA-UMC-MTCONNECT-ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)** — véritables points de terminaison XML `/probe` et `/current` MTConnect avec sortie en mode dégradé.

*Outils Complémentaires*
- **[HYDRA-UMC-DASHBOARD-AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)** — panneaux de Résumés Intelligents et de Mise en Évidence d'Anomalies sur DATALAKE/ANOMALY-DETECTOR, avec un repli statistique honnête.
- **[HYDRA-UMC-TOOL-CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)** — CLI de flotte avec un contrat réel et stable de codes de sortie, un client réel et en direct de la propre API de HYDRA-UMC-SERVER.
- **[HYDRA-UMC-WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)** — application compagnon WearOS avec des motifs d'alerte haptique et un relais vocal vers le téléphone jumelé (pas encore exécutée sur une montre physique).
- **[HYDRA-UMC-CONNECTOR-HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)** — catalogue de capacités d'adaptateurs externes, GET uniquement par conception.
- **[HYDRA-UMC-OS-REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)** — construit une image fraîche de la CM5 depuis les sources, un autre membre d'"Ecosystem Operations".
- **[HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)** — outil administratif de bureau qui découvre, clone et met à jour chaque dépôt de cet écosystème.
- **[URTC-SMART-RACK](https://github.com/JuanenRac/URTC-SMART-RACK)** — firmware pour un rack de montage de cartes avec décodage réel d'ID d'outil et logique de préchauffage Smart Idle.
- **[URTC-VISION-TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)** — firmware plus un véritable compagnon de vision Python pour une tête d'inspection thermique/RGB.

## 📚 Documentation

Où lire la suite :

* **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** — objectif, les cinq pièces cibles, architecture cible, et relations avec l'écosystème.
* **[docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md)** — chaque sous-commande, ses options, et le contrat de codes de sortie.
* **[docs/CONTRACTS.md](docs/CONTRACTS.md)** — la forme réelle, champ par champ, des cinq contrats.
* [Base de sécurité de l'écosystème](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md)
* [Modèle de menaces de l'écosystème](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md)
* [Journal des modifications de ce dépôt](CHANGELOG.md)
* [Licence de ce dépôt](LICENSE.md)

## 🤝 Contribuer et communauté

* Avant une pull request, exécutez `HYDRA_UMC_CI=1 py -3 tools/ci_validate.py` (ou `HYDRA_UMC_CI=1 python3 tools/ci_validate.py`) : il doit afficher `CI_VALIDATION=PASS`. N'exécutez pas `build.sh` ni `build.bat` pour cette vérification ; compiler n'est pas vérifier.
* Les huit README sont écrits à partir d'une source unique dans HYDRA-UMC-DOCS ; ne les modifiez pas à la main. Changez la source et réécrivez-les avec `tools/make_readmes.py`.
* N'affirmez pas dans un README ce qui n'a pas tourné : écrivez « simulé » ou « non essayé sur matériel » quand c'est la vérité.
* Voir [CONTRIBUTING.md](CONTRIBUTING.md), le [code de conduite](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) et [SUPPORT.md](SUPPORT.md).

## 👤 AUTEUR

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 LICENCE

GPL-3.0-or-later - [LICENSE](LICENSE).

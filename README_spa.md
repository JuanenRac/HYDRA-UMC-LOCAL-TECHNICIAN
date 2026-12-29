<!-- =============================================================================
HYDRA-UMC-LOCAL-TECHNICIAN - Local, policy-gated maintenance assistant
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/HYDRA_UMC_BANNER.svg" alt="HYDRA-UMC-LOCAL-TECHNICIAN banner" width="100%">
</p>

# 🤖 HYDRA-UMC-LOCAL-TECHNICIAN

<p align="center"><a href="README.md">🇺🇸 English</a> | 🇪🇸 <b>Español</b> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 简体中文</a> | <a href="README_jpn.md">🇯🇵 日本語</a> | <a href="README_por.md">🇵🇹 Português</a></p>

### 🛡️ Técnico de IA Local con Permisos Acotados por Política

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Language-Python%203.11%2B-blue.svg" alt="Language">
  <img src="https://img.shields.io/badge/Core-stdlib%20only-brightgreen.svg" alt="Core">
  <img src="https://img.shields.io/badge/Phase-1%2C%203%20%26%204%20of%206%20complete-367BF5.svg" alt="Phase">
  <img src="https://img.shields.io/badge/Tests-499%20passing-2ea44f.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.2.7-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-0F6CBD.svg" alt="Maturity">
</p>

---

**Comprobación de honestidad - qué funciona realmente hoy:** la política de niveles de riesgo (`policy/risk_levels.py`), la lista fija de herramientas permitidas (`policy/tool_matrix.py`), los cinco validadores de contrato (`contracts.py` + `contracts/*.schema.json`), el límite de defensa contra inyecciones (`knowledge/trust.py`, `knowledge/redaction.py`), el índice de conocimiento TF-IDF local (`knowledge/index.py`, Fase 1), las 10 herramientas OBSERVE declaradas con manejador real (`orchestrator/dispatch.py` + `orchestrator/allowlist.py`: `service.status`, `storage.usage`, `network.port_status`, `network.connectivity`, `system.temperature`, `manifest.read`, `logs.read`, `process.list`, `update.pending`, `knowledge.search`), la construcción real de `EvidenceBundle`/`MaintenanceProposal` (`escalation/evidence.py`, `escalation/proposal.py`, Fase 4), y una CLI real sobre todo lo anterior (`tools list`/`tools call`/`escalation evidence`/`escalation propose`, primera porción de la Fase 5) están testeadas (499 tests más 149 subtests pasando entre `tests/unit/` y `tests/adversarial/`) - las Fases 1, 3 y 4 están completas, la Fase 5 está iniciada. `update.pending` necesita la dependencia opcional `hydra-umc-updater` (extra `update-check`) para consultar GitHub de verdad, y degrada honestamente (`available: false`) sin ella. No hay ningún modelo incorporado (el asistente opcional se conecta al endpoint de chat que se configure y solo escribe consejos) ni integración con HYDRA-UMC-SERVER en ningún lugar de este repositorio, y nada en este código puede actuar sobre un `MaintenanceProposal` todavía - el resto de la Fase 5 (la API integrada con HYDRA-UMC-SERVER, y la voz) del Roadmap más abajo siguen siendo totalmente aspiracionales, sin ningún código detrás. Ver `CHANGELOG.md` para lo que se ha entregado exactamente hasta ahora.

**Resultados firmados.** Un `ToolResult` nombra ahora la `tool` que lo hizo y, cuando hay una clave local configurada (`HYDRA_UMC_LOCAL_TECHNICIAN_RESULT_KEY`, o `..._FILE` con un fichero, de 16 caracteres o más, fuera del repositorio), lleva una `signature`: HMAC-SHA256 sobre el JSON canónico de todo el resultado. Al construir un paquete de evidencia se rechaza un resultado sin firmar, falsificado o presentado como de otra herramienta; sin clave no se firma nada y no se rechaza nada, como antes. Los dos campos son opcionales en el contrato, de modo que los resultados anteriores siguen siendo válidos.

**Herramientas opcionales, cerradas por defecto.** `journal.read` (el diario de systemd de una unidad de la lista permitida) y `server.metrics` (las muestras numéricas de un punto de métricas de la lista permitida) se rechazan, antes de leer nada, hasta que el fichero de configuración las active (`tools.journalRead.enabled`, `tools.serverMetrics.enabled`); no están entre las diez de arriba.

---

> **Estado de seguridad física y de ciberseguridad:** este ecosistema no es un sistema de seguridad certificado. Todavía no existe una ruta de E-STOP por hardware, ni límites ni enclavamientos aplicados por el firmware; los comandos de movimiento solo han movido máquinas reales en una impresora 3D y en una máquina de pick and place (no en una CNC ni en un láser), y ninguna parada de aquí es una función de seguridad; las imágenes de firmware se comprueban con CRC-32 y una firma Ed25519, y una compilación de versión rechaza las claves de desarrollo publicadas (los cargadores de URTC detrás del relé ya no usan una clave compartida: la placa principal verifica un registro Ed25519 contra una tabla de claves públicas, y una placa de expansión instala una imagen solo cuando la placa principal le ha confirmado esa imagen exacta); TLS y TLS mutuo son opcionales y están desactivados por defecto; aún no se ha poblado ni probado ninguna placa propia. Lee la [línea base de seguridad](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md) y el [modelo de amenazas](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md) antes de fiarte de cualquier afirmación de aquí para la seguridad de una persona.

---

## 📋 De un vistazo

| | |
|---|---|
| Versión | `0.2.7` |
| Madurez | Funcional |
| Tests | 499 (`python -m pytest -q tests`) |
| Tecnología | Python 3.11+ / JSON Schema / HailoRT GenAI (optional, later phase) / systemd (cm5 role, Linux only) |
| Destino | La Raspberry Pi CM5 de una celda HYDRA-UMC |
| En hardware real | Solo simulado: probado con emuladores, dobles de prueba o simuladores; no consta ninguna ejecución en hardware real para esta versión |

**Ir a:** [Resumen](#-resumen) · [Arquitectura](#-arquitectura) · [Inicio rápido](#-inicio-rápido) · [Pruebas](#-pruebas) · [Estructura del repositorio](#-estructura-del-repositorio) · [Proyectos relacionados](#-proyectos-relacionados)

## 🚦 Estado del proyecto

Cada línea es una parte de este repositorio y la luz dice hasta dónde llega hoy. Se escribe con lo que el repositorio puede demostrar (pruebas, compilaciones, ejecuciones), no con lo previsto.

🟢 Hecho y verificado · 🟡 Funciona, con límites conocidos · 🟠 Hecho a medias o sin verificar · 🔴 Sin hacer o sin funcionar

| Área | Estado | Qué significa aquí |
|---|---|---|
| Software | 🟡 | Funciona para su propósito principal; la comprobación de honestidad de este README lista lo que aún falta |
| Pruebas | 🟢 | 499 pruebas automáticas, ejecutadas en cada cambio |
| Hardware real | 🟠 | Solo simulado: probado con emuladores, dobles de prueba o simuladores; no consta ninguna ejecución en hardware real para esta versión |
| Interfaz y protocolos | 🟡 | Las rutas o los mensajes que ofrece están documentados y probados con un cliente; aún no los han usado todos los clientes |
| Integración | 🟠 | Sus mensajes y rutas se comprueban contra los contratos compartidos del SDK; no ha funcionado junto con el equipo real |
| Seguridad | 🟡 | El control de acceso, los límites de entrada o las firmas están implementados y probados en un ordenador; nadie ajeno al proyecto los ha revisado |
| Despliegue | 🟠 | Existe un instalador; todavía no se ha ejecutado en el banco de pruebas de la CM5 como servicio |
| Operación | 🟠 | Escribe registros; todavía no tiene punto de métricas ni de salud |
| Documentación | 🟢 | README en ocho idiomas, comprobado contra el manifiesto en cada cambio |

## 🎯 Resumen

HYDRA-UMC-LOCAL-TECHNICIAN es una IA local especializada para el propio
ecosistema HYDRA-UMC: observa, explica, diagnostica y propone
mantenimiento para los servicios y nodos del propio ecosistema - nunca
entrena un nuevo modelo fundacional, y nunca actúa generando texto. Su
plataforma objetivo es la CM5, usando el acelerador Hailo-10H una vez
instalado, pero la Fase 0 no necesita ninguno de los dos: todo en esta
entrega es Python puro validando datos puros.

**Principio no negociable:** la IA nunca obtiene autoridad generando una
respuesta. La política, los permisos y la confirmación humana deciden
cada acción real - nunca las propias palabras del modelo.

Esta entrega trae ocho piezas reales y de utilidad independiente:

1. **Política de niveles de riesgo** (`policy/risk_levels.py`) - seis
   niveles ordenados, de `INFORM` a `PHYSICAL_ACTION`, cada uno con una
   política real y probada (si puede leer una herramienta, si puede
   mutar, si requiere confirmación, si está implementado). Los dos
   niveles superiores están declarados solo por completitud del
   contrato - genuinamente no implementados en ningún lugar de este
   código.
2. **Matriz de herramientas** (`policy/tool_matrix.py`) - una lista
   blanca fija de diez nombres reales de herramienta de nivel
   `OBSERVE`. Un nombre de herramienta ausente de este diccionario nunca
   puede llamarse, punto - las 10 ya están conectadas a un manejador
   real (ver los puntos 5 y 6 más abajo).
3. **Contratos reales** (`contracts/*.schema.json` + `contracts.py`) -
   `ToolRequest`, `ToolResult`, `MaintenanceProposal`, `EvidenceBundle` y
   `PatchVerificationReport`, cada uno con un archivo JSON Schema
   normativo y un validador Python solo-stdlib copiado de él campo a
   campo.
4. **Límite de defensa contra inyección** (`knowledge/trust.py` +
   `knowledge/redaction.py`) - el contenido no confiable (un README, una
   línea de log, un mensaje de commit) siempre se envuelve como
   `UntrustedText`, un tipo sin ningún método que pueda producir jamás
   una llamada a herramienta. La única forma real de construir un
   `ToolRequest` toma campos ya tipados y ya separados, y rechaza
   cualquier nombre de herramienta no registrado o no implementado antes
   de que el objeto llegue a existir.
5. **Orquestador de herramientas** (`orchestrator/dispatch.py` +
   `orchestrator/allowlist.py`, Fase 3) - `dispatch_tool_request()`
   ejecuta de verdad un `ToolRequest` ya validado y devuelve un
   `ToolResult` real: `service.status` (`systemctl is-active` real),
   `storage.usage` (`shutil.disk_usage`), `network.port_status` (una
   sonda de socket real), `network.connectivity` (una petición HTTP GET
   real que informa del código de estado propio del endpoint - una
   comprobación genuinamente distinta de `network.port_status`, la misma
   distinción real que traza el propio `inventory.py` de
   HYDRA-UMC-OPS-AGENT entre una conexión TCP básica y un GET real de
   salud), `system.temperature` (la ruta sysfs real de la zona térmica de
   Linux), `manifest.read` (una lectura real de `hydra-umc.project.json`),
   `logs.read` (una cola acotada y saneada de un archivo de log en lista
   blanca), `process.list` (una coincidencia de subcadena real y en
   lista blanca contra `/proc/<pid>/cmdline`), y `update.pending`
   (reutiliza el propio descubrimiento real en GitHub y la comparación
   de versiones de HYDRA-UMC-UPDATER, dependencia opcional). Ninguna de
   estas acepta directamente una ruta/host/puerto/URL/nombre de
   unidad/patrón en bruto - solo un nombre simbólico corto resuelto a
   través de un `OrchestratorConfig` fijo, así que el propio texto de un
   documento envenenado nunca puede nombrar un objetivo real arbitrario,
   solo un nombre ya en la lista blanca.
   Lo que devuelve un manejador está acotado y redactado en la frontera: la línea de comandos de un proceso, un extracto de conocimiento y las líneas de log de un paquete de evidencia pasan por la misma redacción de secretos que `logs.read`, `manifest.read` solo devuelve cuatro cadenas cortas y `network.connectivity` informa de una redirección en lugar de seguirla.
6. **Índice de conocimiento recuperable** (`knowledge/index.py`, Fase 1)
   - un motor de búsqueda TF-IDF local y real
   (tokenize/build_index/search), portado sin cambios del ya probado
   `index.py` de HYDRA-UMC-DOCS-QA, más una nueva ingesta acotada para
   fuentes Markdown (fragmentos por encabezado) y JSON (un archivo
   completo por fragmento - un manifiesto o esquema de contrato nunca se
   divide de forma útil a mitad de objeto). Conectado como la décima
   herramienta, `knowledge.search`, a través del nuevo
   `resolve_knowledge_source()` de `orchestrator/allowlist.py`: quien
   llama solo puede nombrar una fuente simbólica ya en lista blanca,
   nunca una ruta en bruto, y cada coincidencia real devuelta sigue
   envuelta como `UntrustedText` antes de salir del manejador. El propio
   recorrido está acotado (número de archivos, tamaño por archivo)
   incluso para una raíz legítimamente en lista blanca - nunca a ciegas,
   nunca todo el disco.
7. **Escalado: evidencia y propuestas** (`escalation/`, Fase 4) -
   `evidence.assemble_evidence_bundle()` convierte un lote real de
   `ToolResult` ya ejecutados y ya validados en un `EvidenceBundle` real,
   siguiendo el mismo patrón que el `incident.py` de HYDRA-UMC-OPS-AGENT:
   derivación pura a partir de datos ya observados, nunca una llamada a
   IA. `proposal.propose_maintenance()` es un constructor/validador real
   de `MaintenanceProposal` - deliberadamente NO un generador, ya que
   todavía no existe motor de inferencia y el principio no negociable de
   este proyecto descarta inventar un diagnóstico. Hoy solo un operador
   humano aporta `diagnosis`/`steps`/`rollback`; la única salvaguarda
   real que añade este módulo es que cada entrada de `citedEvidence`
   debe coincidir literalmente con el campo `evidence` de un resultado
   de herramienta ya observado, o la propuesta se rechaza de plano.
   `confirmationRequired` nunca es configurable por quien llama - es
   siempre exactamente lo que ya dice la política de
   `policy/risk_levels.py` para el riesgo declarado de la propuesta.
   Nada en este código puede actuar sobre un `MaintenanceProposal`
   todavía.
8. **Superficie CLI** (`cli.py`, primera porción real de la Fase 5) -
   `tools list`/`tools call` y `escalation evidence`/`escalation
   propose` dan a cada pieza anterior una línea de comandos real por
   primera vez (hasta ahora solo eran alcanzables desde un test). No
   añade autoridad propia: `tools call` construye un `ToolRequest` con
   el mismo `build_tool_request_from_model_output()` que ya usa cada
   test y lo ejecuta con el mismo `dispatch_tool_request()` - solo
   alcanza herramientas de nivel OBSERVE, porque nada por encima de
   OBSERVE está implementado en este código. `--config` carga un
   `OrchestratorConfig` real desde un archivo JSON (o recurre a
   `default_config()`); sigue sin haber forma de nombrar una ruta/host/
   puerto en bruto directamente en la línea de comandos.

```
$ hydra-umc-local-technician contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
VALID: tests/fixtures/tool_request.valid.json (ToolRequest)

$ hydra-umc-local-technician contracts validate tests/fixtures/tool_request.invalid.json --contract ToolRequest
INVALID: tests/fixtures/tool_request.invalid.json (ToolRequest): ...
```

No hay invocación por defecto/sin argumentos ni interfaz gráfica en esta
entrega - ver [docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md) para la
superficie de comandos real y completa.

## 🧩 Papel en HYDRA-UMC

**HYDRA-UMC-LOCAL-TECHNICIAN** es el asistente de mantenimiento local del ecosistema: observa, explica y propone, y el texto de un modelo nunca es autoridad para actuar. Sus herramientas están permitidas y son de solo lectura, y lo que encuentra se entrega a personas o a `HYDRA-UMC-OPS-AGENT` como pruebas y propuestas.

> **Plataforma:** donde este README dice CM5, se refiere al banco piloto que funciona hoy; la plataforma objetivo de HYDRA-UMC es una NVIDIA Jetson Orin NX de 16 GB, un diseño que no se ha construido ni probado.

## 🏛️ Arquitectura

<p align="center">
  <img src="images/architecture.svg" alt="HYDRA-UMC-LOCAL-TECHNICIAN architecture" width="100%">
</p>

### ARQUITECTURA Y DECISIONES DE DISEÑO

- **La IA nunca obtiene autoridad generando una respuesta.** Cada
  decisión de diseño de esta entrega existe para proteger este único
  principio - ver [docs/SECURITY_MODEL.md](docs/SECURITY_MODEL.md) para
  el modelo completo.
- **Una herramienta debe estar registrada antes de poder llamarse
  jamás.** `TOOL_MATRIX` de `policy/tool_matrix.py` es la lista completa
  y fija; que `lookup_tool()` devuelva `None` es un rechazo
  incondicional, nunca un caso donde adivinar un nivel de riesgo por
  defecto.
- **El contenido no confiable nunca puede convertirse en un comando.**
  La defensa es arquitectónica (un tipo sin ningún método que produzca
  una herramienta), no un filtro que intenta reconocer texto "con forma
  de instrucción" - un juego perdido de antemano contra una inyección de
  prompt decidida. Ver `tests/adversarial/test_injection_defense.py`, el
  criterio de salida literal de la propia Fase 0.
- **La fuente normativa de un contrato es su archivo JSON Schema.** Las
  listas de campos y validadores de `contracts.py` se copian de
  `contracts/*.schema.json`, campo a campo, siguiendo la misma
  convención que `validation.py` de HYDRA-UMC-SDK - no una segunda
  fuente de verdad independiente.
- **La redacción de secretos es una copia compartida.** `knowledge/redaction.py` es la redacción que mantiene HYDRA-UMC-SDK (`tools/canonical/redaction.py`), idéntica a la del agente de operaciones y comprobada con los mismos casos comunes (`tests/redaction_vectors.json`).
- **Cada petición de herramienta puede auditarse.** Con `--audit-log RUTA` (o `HYDRA_UMC_LOCAL_TECHNICIAN_AUDIT_LOG`, o `auditLog` en el fichero de configuración) cada petición se escribe en un diario JSONL solo de añadir antes de ejecutarse y su resultado después, saneado, cada línea encadenada a la anterior por su SHA-256 y rotado por tamaño. Una petición que no se puede registrar no se ejecuta; `audit-verify RUTA` comprueba la cadena. Desactivado por defecto.
- **`PRIVILEGED_CHANGE` y `PHYSICAL_ACTION` siguen sin implementarse.**
  Una puerta deliberada y permanente hasta que exista un diseño
  dedicado, un camino de autorización separado y, para la acción física,
  interlocks reales - no un olvido por completar más adelante.
- **La recuperación de conocimiento está acotada y en lista blanca,
  nunca a ciegas.** `knowledge.search` solo indexa una raíz ya en lista
  blanca (`resolve_knowledge_source()` de `orchestrator/allowlist.py`),
  y el propio recorrido está acotado por un límite real de número de
  archivos y de tamaño por archivo - "nunca entrenado a ciegas sobre
  todo el disco" se mantiene incluso para una raíz que un operador ya
  decidió que es segura.
- **Esta entrega solo declara, recupera y valida - todavía no actúa.**
  No existe motor de inferencia, ni ejecución real de herramientas por
  encima de OBSERVE, ni integración con HYDRA-UMC-SERVER en ningún lugar
  de este repositorio todavía.

## 🖼️ Capturas de pantalla

Capturadas en un banco de pruebas con datos de ejemplo inventados y sin ninguna instalación real detrás.

<p align="center">
  <img src="images/screenshots/tools.png" alt="Herramientas" width="100%">
</p>

<p align="center"><em>Las herramientas registradas, cada una con su nivel de riesgo.</em></p>

<p align="center">
  <img src="images/screenshots/tool-results.png" alt="Resultados de herramientas" width="100%">
</p>

<p align="center"><em>Lo que observaron las herramientas, con la evidencia de cada resultado.</em></p>

<p align="center">
  <img src="images/screenshots/proposals.png" alt="Propuesta de mantenimiento" width="100%">
</p>

<p align="center"><em>Una propuesta de mantenimiento con su evidencia, pasos, comprobaciones y vuelta atrás; la confirma una persona.</em></p>

## 🚀 Inicio rápido

Requiere Python 3.11 o superior.

```bash
./build.sh  # Linux, macOS (build.bat on Windows)
./run.sh contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
./run.sh --version
```

## 🧪 Pruebas

499 pruebas automáticas se ejecutan con `python -m pytest -q tests`. No necesitan hardware ni nada fuera de esta máquina.

El CI ejecuta `HYDRA_UMC_CI=1 python tools/ci_validate.py`, que comprueba el manifiesto, los documentos, los ocho README y las imágenes.

## 🏗️ Compilación y publicación

```bash
chmod +x build.sh   # una sola vez
./build.sh          # crea .venv, pip install -e ".[dev]", comprobación + pruebas
./run.sh contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
./run.sh --version
```

En Windows: `build.bat`, luego `run.bat contracts validate ...` /
`run.bat --version`. `build-test.sh`/`.bat` hace la misma comprobación de
sintaxis Python no mutante que ya hace el propio workflow de CI, sin
tocar la versión del proyecto ni el CHANGELOG - NO ejecuta la suite de
pruebas; ejecuta `./build.sh`/`build.bat` (o `pytest tests/`
directamente) para la suite de pruebas local completa.

**Resolución de problemas**

- `contracts validate` sale con código `1` y `INVALID: ...`: lee el
  mensaje - nombra el campo exacto y el motivo, no solo que algo falló.
  Revisa [docs/CONTRACTS.md](docs/CONTRACTS.md) para la forma real
  esperada de cada uno de los cinco contratos.
- Una prueba en `tests/adversarial/` falla: es el criterio de salida
  literal de la propia Fase 0 - trata cualquier fallo ahí como una
  regresión real del límite de defensa contra inyección, nunca como una
  prueba a relajar.

## 📂 Estructura del repositorio

<p align="center">
  <img src="images/repository-structure.svg" alt="Repository structure of HYDRA-UMC-LOCAL-TECHNICIAN" width="100%">
</p>

<details>
<summary>Versión en texto del árbol</summary>

```text
HYDRA-UMC-LOCAL-TECHNICIAN/
├── src/hydra_umc_local_technician/   código fuente
│   ├── policy/                       matriz de herramientas, niveles de riesgo, modo de ejecución
│   ├── knowledge/                    índice, niveles de confianza, redacción de secretos
│   ├── orchestrator/                 Fase 3 + Fase 1 - los 10 manejadores reales de herramienta OBSERVE, completo
│   ├── escalation/                   Fase 4 - ensamblado real de EvidenceBundle + construcción de MaintenanceProposal, completo
│   ├── contracts.py                  Validador real solo-stdlib para los cinco contratos mínimos
│   ├── cli.py                        Fase 5 - contracts validate, tools list/call, escalation evidence/propose, --version, serve
│   ├── assistant.py                  asistente abierto opcional: cualquier endpoint de chat, solo consejos
│   ├── webapi.py                     API local de solo lectura: solo GET, loopback por defecto, token fuera de loopback, redactada y acotada
│   └── webui/                        la interfaz de una sola página sin conexión: index.html, app.js, app.css e i18n/ en ocho idiomas
├── contracts/                        Archivos JSON Schema normativos (draft 2020-12) para los cinco contratos
├── tests/                            pruebas automáticas
├── configs/                          configuración de ejemplo y runbooks
├── docs/                             documentos del proyecto
├── tools/                            herramientas del proyecto y comprobaciones del CI
├── images/                           Banner y capturas del README
├── .github/                          flujo de CI y plantillas de incidencias
├── build.sh / build.bat              venv + instalación editable + comprobación + pruebas
├── run.sh / run.bat                  Reenvía un comando CLI real
├── bump_version.py                   Incremento de versión tipo cuentakilómetros (solo lo ejecuta el comando `bump` explícito)
├── bump_manifest_version.py          Sincroniza la versión de hydra-umc.project.json con la nativa (--sync)
├── CHANGELOG.md                      qué cambió en cada versión
├── build-test.sh                     comprobación de compilación sin cambios
├── hydra-umc.project.json            manifiesto: versión, madurez, familia
├── pyproject.toml                    metadatos del paquete
└── test.sh                           ejecuta las pruebas
```

</details>

## 🗺️ Hoja de ruta y límites conocidos

**Límites conocidos hoy**

Esta versión trae la Fase 0, la Fase 1, la Fase 3 y la Fase 4. Lo que queda, en orden de fases:

- **Fase 1 - Conocimiento recuperable (completa).** Un índice local y
  versionado de documentación, manifiestos, contratos y runbooks
  aprobados - nunca entrenado a ciegas sobre todo el disco.
  `knowledge/index.py` porta sin cambios la búsqueda TF-IDF ya probada
  de HYDRA-UMC-DOCS-QA y añade una ingesta acotada y en lista blanca
  para fuentes Markdown y JSON, conectada como la décima herramienta de
  nivel OBSERVE, `knowledge.search`.
- **Fase 2 - Asistente abierto (iniciada: la conexión, no un modelo).** Un asistente opcional (`assistant.py`, `assistant ask`) envía un paquete de evidencia verificado y censurado, o un fichero de texto, a cualquier endpoint de chat compatible con OpenAI e imprime un consejo para una persona. El código no nombra ni recomienda ningún modelo: la dirección, el nombre del modelo, la clave, los límites y el prompt del sistema son ajustes del fichero de configuración. Está cerrado por defecto, solo consulta una dirección de loopback salvo que el dueño lo abra, nunca sigue una redirección, censura lo que envía y lo que recibe, y su texto nunca es una propuesta, un paso ni una aprobación. Ejecutar un modelo pequeño en el acelerador Hailo-10H sigue abierto hasta verificar la compatibilidad real en el hardware.
- **Fase 3 - Orquestador de herramientas (completa: 9 de 9 de la Fase 3, más knowledge.search de la Fase 1).** Código
  determinista que conecta todos los manejadores reales de
  herramienta de nivel `OBSERVE` a `TOOL_MATRIX`, con la política
  forzada en cada llamada. `service.status`, `storage.usage`,
  `network.port_status`, `network.connectivity`, `system.temperature`,
  `manifest.read`, `logs.read`, `process.list` y `update.pending` ya son
  reales (`orchestrator/dispatch.py`).
- **Fase 4 - Propuestas y evidencia (completa).** Construcción real de
  `MaintenanceProposal` y `EvidenceBundle` (`escalation/`), escalando
  hacia el futuro rol de Developer Node de HYDRA-UMC-DEV-SERVER.
  `evidence.assemble_evidence_bundle()` deriva un paquete real a partir
  de `ToolResult` ya observados; `proposal.propose_maintenance()` valida
  y fundamenta una propuesta aportada por un humano contra evidencia
  real - nunca la genera, ya que todavía no existe motor de inferencia.
  Nada en este código puede actuar sobre un `MaintenanceProposal` todavía.
- **Fase 5 - Interfaz de usuario (iniciada: la porción CLI).** Una API
  local integrada en HYDRA-UMC-SERVER/Studio, luego una CLI, luego voz -
  nunca sorteando los límites de política y confirmación que la Fase 0
  ya establece. La porción CLI ya es real: `tools list`/`tools call` y
  `escalation evidence`/`escalation propose` (`cli.py`) alcanzan cada
  pieza real anterior a través del mismo código ya probado y ya
  forzado por política, deliberadamente acotado a lo que vive dentro de
  este mismo repositorio. La API integrada con HYDRA-UMC-SERVER y la voz
  siguen siendo trabajo aparte, entre repos, para una entrega futura.

- **Fase 5 - API local de solo lectura y página web (segunda parte).** `serve` (`webapi.py`, `webui/`) muestra lo que el técnico ya ha producido: el registro de herramientas, los ficheros ToolResult, EvidenceBundle y MaintenanceProposal de un directorio de datos, los manifiestos de los proyectos y el índice de documentos de las fuentes de conocimiento permitidas. Solo responde a GET (cualquier otro método recibe 405), escucha en `127.0.0.1` salvo que se indique otra cosa y entonces exige un token bearer de al menos 24 caracteres, encuentra los elementos listando sus carpetas (nunca uniendo una ruta de la petición), redacta cada respuesta como lo hace la CLI y acota todos los tamaños. La página única no necesita nada de internet y está disponible en inglés, español, alemán, francés, italiano, japonés, chino y portugués de Portugal. Véase [docs/WEB_API.md](docs/WEB_API.md).

El resto de la Fase 5 no existe todavía en este repositorio - ver
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) para lo que cada fase
restante incluye y excluye explícitamente, y
[docs/SECURITY_MODEL.md](docs/SECURITY_MODEL.md) para los invariantes de
seguridad que cada fase debe seguir respetando.

## 🌍 Idiomas

Este README y los documentos del repositorio existen en ocho idiomas: inglés, español, alemán, francés, italiano, japonés, chino y portugués (Portugal). Se escriben a la vez y el CI comprueba que los ocho ficheros tengan las mismas secciones y los mismos enlaces. Este repositorio no tiene pantalla ni catálogo de mensajes propios, así que no hay cadenas de interfaz que traducir.

## 🔗 Proyectos relacionados

Este proyecto es parte del ecosistema de robótica HYDRA-UMC del mismo autor (JuanenRac / Electro Hobby 3D). Vale la pena conocerlos, ya que una petición podría en realidad tratarse de uno de estos en vez de este repositorio.

**Directamente Relacionados**
- **[HYDRA-UMC-COGNITIVE-NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)** — el hub de integración del pipeline cognitivo Hailo-10 sobre el que correrá el futuro motor de inferencia de este técnico.
- **[HYDRA-UMC-OPS-AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)** — es dueño del ciclo de vida de incidencias de mantenimiento (evidencia, diagnóstico, cambio aprobado por humano, despliegue canario, verificación); el propio `knowledge/redaction.py` de este técnico es un port directo de su ya probado `log_redaction.py`, y una fase futura escala paquetes de evidencia reales hacia él, sin saltarse jamás su propio flujo de aprobación.
- **[HYDRA-UMC-DEV-SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)** — el futuro Developer Node al que una fase posterior enviará un `EvidenceBundle` real para estudiarlo, probarlo y preparar un parche revisado - nunca un canal directo y automático de parcheo.
- **[HYDRA-UMC-SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)** — definirá los contratos compartidos y versionados con los que los propios `contracts/*.schema.json` locales de este proyecto están pensados para reconciliarse, en cuanto también existan ahí.
- **[HYDRA-UMC-SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)** — el futuro punto de entrada autenticado que alojará el propio endpoint, sesiones, roles y rastro de auditoría de este técnico.

**También Parte del Ecosistema**

*Núcleo de Hardware y Plataforma*
- **[HYDRA-UMC](https://github.com/JuanenRac/HYDRA-UMC)** — el diseño de la placa madre del brazo robótico: host NVIDIA Jetson Orin NX + STM32H757 de doble núcleo (la CM5 queda como banco piloto), pensado para coordinar hasta 8 brazos herramienta por CAN-OTA/SPI-OTA (firmware en fase temprana; todavía no hay ninguna placa poblada).
- **[HYDRA-UMC-OS](https://github.com/JuanenRac/HYDRA-UMC-OS)** — capa de producto reproducible de Raspberry Pi OS para la CM5: agente de solo lectura, config/perfiles validados, aprovisionamiento WiFi de primer contacto.

*Backend Principal y Clientes*
- **[HYDRA-UMC-STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)** — panel de control web con visualización 3D multi-robot en tiempo real.
- **[HYDRA-UMC-SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)** — centro de mando de escritorio (PySide6) para varios servidores a la vez.
- **[HYDRA-UMC-ANDROID-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)** — app de control nativa Android con login biométrico y un compañero Wear OS emparejado.
- **[HYDRA-UMC-IOS-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)** — app de control iOS/iPadOS (SwiftUI) con sincronización WebSocket en tiempo real.
- **[HYDRA-UMC-DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)** — interfaz táctil nativa para la pantalla DSI de 7" a bordo, embebida en la propia CM5.
- **[HYDRA-UMC-EDITOR-URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)** — creador/editor gráfico de URDF de escritorio que sube modelos terminados al propio catálogo de STUDIO.
- **[HYDRA-UMC-EDITOR-STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)** — editor de escritorio de modelos STL, que transforma/reemplaza/quita/añade piezas reales en el mismo catálogo de modelos que también edita HYDRA-UMC-EDITOR-URDF.
- **[HYDRA-UMC-BRIDGE-AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)** — barrera de coordinación para flotas AGV/AMR mediante un publicador MQTT VDA 5050 (probado solo contra una flota emulada).
- **[HYDRA-UMC-BRIDGE-CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)** — coordinador de alto nivel para celdas CNC con acceso a estado/bytes de control GRBL (probado solo contra un emulador).
- **[HYDRA-UMC-BRIDGE-DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)** — barrera de coordinación para droides con patas/humanoides, con un emisor de comandos para Boston Dynamics Spot (probado solo contra un emulador).
- **[HYDRA-UMC-BRIDGE-LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)** — coordinador de celdas láser que lee 3 señales GPIO de llave/carcasa/enclavamiento (probado solo contra un chip simulado; no puede armar ni disparar un láser).
- **[HYDRA-UMC-BRIDGE-OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)** — coordinador seguro de alto nivel de flujo de placas para pick-and-place OpenPnP.
- **[HYDRA-UMC-BRIDGE-PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)** — límite de coordinación seguro para impresoras 3D Moonraker/Klipper, con comandos de trabajo realmente controlados.
- **[HYDRA-UMC-BRIDGE-ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)** — coordinador con un transporte ROS 2 rclpy importado de forma perezosa (todavía no ejecutado contra una instalación de ROS 2).
- **[HYDRA-UMC-BRIDGE-UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)** — barrera de coordinación para UAV equipados con cámara, con un emisor de comandos MAVLink (probado solo contra un emulador).

*Plataforma de Herramientas URTC*
- **[URTC](https://github.com/JuanenRac/URTC)** — firmware para la placa física Universal Robot Tool Controller, 25+ perfiles de herramienta por bus CAN.
- **[URTC-FLASHER](https://github.com/JuanenRac/URTC-FLASHER)** — herramienta gráfica de escritorio para flashear placas URTC, CAN-OTA además de SWD/JTAG de chip completo.
- **[URTC-TESTER](https://github.com/JuanenRac/URTC-TESTER)** — herramienta de diagnóstico CAN en vivo de escritorio para placas URTC, un panel por perfil de herramienta.
- **[URTC-WEB-STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)** — alternativa en navegador a URTC-TESTER vía la Web Serial API, sin instalación local.
- **[URTC-GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)** — pasarela delante del bus CAN de URTC: lista de identificadores permitidos, límite de tasa y clave de sesión; software probado en ordenador, aún no en un bus real.

*Nodo de Visión IA (Hailo-8)*
- **[HYDRA-UMC-VISION-NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)** — hub de integración del pipeline de visión Hailo-8, con una comprobación real de disponibilidad de hardware por etapa.
- **[HYDRA-UMC-DETECTION-HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)** — registro real de modelos compilados con verificación de carga segura por arquitectura/checksum Hailo.
- **[HYDRA-UMC-VISION-STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)** — pipeline GStreamer real + generador de config MediaMTX con un límite de integración HailoRT real.
- **[HYDRA-UMC-VISUAL-SERVOING-API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)** — ley de corrección Position-Based Visual Servoing con autorización condicionada al estado de zona; todavía sin estimación de pose por cámara.
- **[HYDRA-UMC-SAFETY-ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)** — lógica v0 de invasión de zona, vigencia de calibración y solicitud de E-STOP que toma las posiciones de los objetos de un fichero; ningún detector la alimenta y todavía no hay un E-STOP físico conectado.

*Nodo Cognitivo de IA (Hailo-10)*
- **[HYDRA-UMC-VLA-ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)** — codificación/decodificación real de action-tokens y generación de trayectoria para un modelo Visión-Lenguaje-Acción.
- **[HYDRA-UMC-VOICE-UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)** — front-end de voz real (VAD + parser de intención) con un relay a Watch acotado y con confirmación.
- **[HYDRA-UMC-SEMANTIC-PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)** — descomposición de tareas real basada en reglas y recuperación semántica de errores sobre códigos de error del MCU.
- **[HYDRA-UMC-DOCS-QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA)** — búsqueda documental real TF-IDF solo stdlib sobre la propia documentación Markdown de este ecosistema.

*Orquestación y Enjambre*
- **[HYDRA-UMC-ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)** — hub de integración con un contrato real de informe de salud gRPC/Protobuf y máquina de estados de misión.
- **[HYDRA-UMC-JOB-DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)** — cola de trabajos real basada en prioridad con deduplicación, sobre una API HTTP real.
- **[HYDRA-UMC-NODE-HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)** — vigilante real de salud de flota basado en gRPC, con su propio retry/backoff y detección de discrepancia de identidad.
- **[HYDRA-UMC-PATH-PLANNER-3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)** — planificador de trayectoria 3D real basado en RRT con validación real de colisión de obstáculos/espacio de trabajo.
- **[HYDRA-UMC-SWARM-SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)** — sincronización de estado CRDT LWW-Element-Map real, probada por propiedades para convergencia multi-célula.

*Gemelo Digital y Simulación*
- **[HYDRA-UMC-TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)** — hub de integración del motor de gemelo digital, con un contrato real de sincronización de compatibilidad de versiones.
- **[HYDRA-UMC-HIL-BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)** — enrutador hardware-in-the-loop con un enclavamiento de software por colisión entre simulación y hardware real (probado sin hardware real).
- **[HYDRA-UMC-PHYSICS-REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)** — cinemática directa real y validación de límites de junta sobre un subconjunto URDF real.
- **[HYDRA-UMC-SYNTHETIC-DATA-GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)** — generador procedural real de escenas 2D con exportación de anotaciones YOLO/COCO.

*Datos y Analítica*
- **[HYDRA-UMC-DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)** — almacén real de series temporales con sqlite3 con una API HTTP real de ingesta/consulta.
- **[HYDRA-UMC-ANOMALY-DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)** — detector de anomalías real por FFT + línea base estadística, con monitorización de deriva.
- **[HYDRA-UMC-PRODUCTION-REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)** — cálculo real de OEE/disponibilidad sobre el histórico de DATALAKE, con exportación CSV reproducible.
- **[HYDRA-UMC-TELEMETRY-COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)** — pipeline real de ingesta CAN/WebSocket hacia DATALAKE, con deduplicación de secuencia.

*Pasarela Industrial*
- **[HYDRA-UMC-GATEWAY-INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)** — hub de integración que enlaza con protocolos industriales, con una capa real de lista blanca de comandos/backpressure.
- **[HYDRA-UMC-OPCUA-SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)** — espacio de direcciones OPC-UA real, verificado con una sesión de cliente de protocolo binario real.
- **[HYDRA-UMC-MQTT-BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)** — broker MQTT real con autenticación opcional por cliente y ACLs de topic.
- **[HYDRA-UMC-MTCONNECT-ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)** — endpoints XML reales `/probe` y `/current` de MTConnect con salida en modo degradado.

*Herramientas Complementarias*
- **[HYDRA-UMC-DASHBOARD-AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)** — paneles de Resúmenes Inteligentes y Resalte de Anomalías sobre DATALAKE/ANOMALY-DETECTOR, con un respaldo estadístico honesto.
- **[HYDRA-UMC-TOOL-CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)** — CLI de flota con un contrato real y estable de códigos de salida, un cliente real y en vivo de la propia API de HYDRA-UMC-SERVER.
- **[HYDRA-UMC-WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)** — app compañera de WearOS con patrones de alerta háptica y un relé de voz al teléfono emparejado (todavía no ejecutada en un reloj físico).
- **[HYDRA-UMC-CONNECTOR-HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)** — catálogo de capacidades de adaptadores externos, GET-only por diseño.
- **[HYDRA-UMC-OS-REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)** — construye una imagen fresca de la CM5 desde el código fuente, otro hermano de "Ecosystem Operations".
- **[HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)** — herramienta administrativa de escritorio que descubre, clona y actualiza cada repositorio de este ecosistema.
- **[URTC-SMART-RACK](https://github.com/JuanenRac/URTC-SMART-RACK)** — firmware para un rack de montaje de placas con decodificación real de ID de herramienta y lógica de precalentamiento Smart Idle.
- **[URTC-VISION-TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)** — firmware más un compañero de visión Python real para un cabezal de inspección térmica/RGB.

## 📚 Documentación

Dónde leer más:

* **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** — propósito, las cinco piezas objetivo, arquitectura objetivo, y relaciones del ecosistema.
* **[docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md)** — cada subcomando, sus flags, y el contrato de códigos de salida.
* **[docs/CONTRACTS.md](docs/CONTRACTS.md)** — la forma real campo a campo de los cinco contratos.
* [Base de seguridad del ecosistema](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md)
* [Modelo de amenazas del ecosistema](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md)
* [Historial de cambios de este repositorio](CHANGELOG.md)
* [Licencia de este repositorio](LICENSE.md)

## 🤝 Contribuir y comunidad

* Antes de un pull request ejecuta `HYDRA_UMC_CI=1 py -3 tools/ci_validate.py` (o `HYDRA_UMC_CI=1 python3 tools/ci_validate.py`): debe imprimir `CI_VALIDATION=PASS`. No ejecutes `build.sh` ni `build.bat` para esta comprobación; compilar no es comprobar.
* Los ocho README se escriben desde una sola fuente en HYDRA-UMC-DOCS; no los edites a mano. Cambia la fuente y vuelve a escribirlos con `tools/make_readmes.py`.
* No afirmes en un README lo que no se ha ejecutado: di «simulado» o «sin probar en hardware» cuando esa sea la verdad.
* Mira [CONTRIBUTING.md](CONTRIBUTING.md), el [código de conducta](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) y [SUPPORT.md](SUPPORT.md).

## 👤 AUTOR

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 LICENCIA

GPL-3.0-or-later - [LICENSE](LICENSE).

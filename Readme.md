# GOLLAMA DEV AGENT

**GOLLAMA DEV AGENT** è un assistente di sviluppo AI avanzato progettato per lavorare direttamente sul tuo PC utilizzando **Ollama** come motore LLM.  
Supporta la creazione e modifica di file, gestione del filesystem, esecuzione di comandi shell, creazione di progetti Python, gestione Git e molto altro.

È pensato per essere un vero **AI‑powered development companion**, capace di automatizzare task reali di sviluppo.

---

## 🚀 Funzionalità principali

### 🧠 Intelligenza artificiale locale
- Utilizza **Ollama** come backend LLM  
- Mantiene il contesto della conversazione  
- Risponde in modo strutturato tramite JSON controllato  

### 📁 Gestione del filesystem
Supporta azioni come:
- Creazione file  
- Modifica file  
- Creazione cartelle  
- Copia/spostamento file  
- Eliminazione file  

### 🖥️ Esecuzione comandi shell
- Installazione librerie (`pip install`)  
- Inizializzazione repository Git  
- Esecuzione script  
- Comandi personalizzati  

### 🔐 Modalità di sicurezza
- **Sandbox mode (default)** → tutte le operazioni restano in `workspace/`  
- **Unsafe mode** → accesso completo al filesystem e alla shell  

Attivazione da CLI:
- unsafe on
- unsafe off


---

## 🧩 Architettura modulare

- `PromptManager` → gestisce il contesto e il system prompt  
- `LLMClient` → comunica con Ollama  
- `ActionParser` → interpreta il JSON del modello  
- `CommandRouter` → esegue le azioni richieste  
- `FileManager` → gestisce il filesystem  
- `Sandbox` → controlla i permessi  

---

## 🖥️ Avvio dell’agente

Da terminale:

```bash
python -m ai_dev_agent.cli.main

```
Comparirà il banner:
```
GOLLAMA DEV AGENT
AI‑powered Development Assistant — Ollama + Python
```

⚠️ Modalità Unsafe

Per permettere all’agente di:
- creare progetti Python ovunque
- installare librerie
- modificare file reali
- gestire Git

attiva:
```
unsafe on
```

📦 Requisiti
- Python 3.10+
- Ollama installato e in esecuzione
- Modello LLM configurato (es. llama3)

📁 Struttura del progetto

```
ai_dev_agent/
│
├── agent/
│   ├── core/
│   ├── filesystem/
│   ├── models/
│   ├── utils/
│
├── cli/
│   ├── main.py
│   ├── banner.py
│
├── workspace/   ← sandbox
│
└── README.md
```


📜 Licenza

Progetto personale di Gabriele De Marco.
Utilizzabile liberamente per scopi personali e di sviluppo.


📦 requirements.txt

Questo file include solo ciò che serve realmente al tuo agente:
```
requests
pyyaml
```

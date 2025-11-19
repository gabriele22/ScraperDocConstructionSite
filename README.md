# Sistema di Scraping Documenti Normativi

Sistema modulare per il download automatico di documenti normativi relativi a edilizia, sicurezza sul lavoro e cantieri.

## 📋 Indice

- [Caratteristiche](#caratteristiche)
- [Fonti](#fonti)
- [Struttura del Progetto](#struttura-del-progetto)
- [Installazione](#installazione)
- [Utilizzo](#utilizzo)
- [Configurazione](#configurazione)
- [Aggiungere Nuovi Documenti](#aggiungere-nuovi-documenti)
- [Aggiungere Nuovi Scraper](#aggiungere-nuovi-scraper)
- [Architettura](#architettura)

## ✨ Caratteristiche

- **Modulare**: Architettura basata su classi facilmente estendibile
- **Configurabile**: Configurazione centralizzata in `config.py`
- **Robusto**: Gestione errori, retry automatici, validazione file
- **Intelligente**:
  - Scarica automaticamente l'atto completo da Normattiva
  - Ricerca ricorsiva dei PDF su INAIL
  - Skip dei file già scaricati
- **Tracciabile**: Metadata JSON per ogni documento scaricato

## 🌐 Fonti

### Normattiva.it
Testi di legge completi in formato testuale:
- D.Lgs 81/2008 (Sicurezza sul Lavoro)
- DPR 380/2001 (Testo Unico Edilizia)
- D.Lgs 50/2016 (Codice Appalti)
- E molti altri...

### INAIL.it
Pubblicazioni, guide e manuali in formato PDF su:
- Sicurezza nei cantieri
- Prevenzione rischi
- Dispositivi di protezione

## 📁 Struttura del Progetto

```
ScraperDocConstructionSite/
├── main.py                 # Entry point principale
├── config.py              # Configurazione centralizzata
├── doc_urls.py            # Lista URL documenti Normattiva
├── scrapers/              # Modulo scrapers
│   ├── __init__.py
│   ├── base_scraper.py    # Classe base astratta
│   ├── normattiva_scraper.py
│   └── inail_scraper.py
├── utils/                 # Utility comuni
│   ├── __init__.py
│   └── helpers.py         # Funzioni di supporto
├── data/                  # Directory output (creata automaticamente)
│   └── normativa/
│       ├── normattiva/    # Documenti .txt da Normattiva
│       ├── inail/         # PDF da INAIL
│       └── metadata/      # Metadata JSON
├── venv/                  # Virtual environment
└── README.md              # Questo file
```

## 🚀 Installazione

### Prerequisiti

- Python 3.8+
- pip

### Setup

1. **Clona il repository** (o naviga nella directory)
   ```bash
   cd ScraperDocConstructionSite
   ```

2. **Crea virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Attiva virtual environment**
   ```bash
   # Linux/Mac
   source venv/bin/activate

   # Windows
   venv\Scripts\activate
   ```

4. **Installa dipendenze**
   ```bash
   pip install requests beautifulsoup4
   ```

## 💻 Utilizzo

### Comando Base

```bash
python main.py
```

Questo comando scarica documenti da **tutte** le fonti (Normattiva + INAIL).

### Opzioni Disponibili

```bash
# Scarica solo da Normattiva
python main.py --normattiva

# Scarica solo da INAIL
python main.py --inail

# Mostra help
python main.py --help
```

### Output

I documenti vengono salvati in:
- **Normattiva**: `data/normativa/normattiva/*.txt`
- **INAIL**: `data/normativa/inail/*.pdf`
- **Metadata**: `data/normativa/metadata/*.json`

### Esempio di Metadata

Ogni documento ha un file JSON con i metadati:

```json
{
  "fonte": "Normattiva",
  "titolo": "decreto_legislativo_2008-04-09_81",
  "url": "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81",
  "data_download": "2025-11-05 23:16:42",
  "num_caratteri": 645684
}
```

## ⚙️ Configurazione

### Modificare le Impostazioni

Modifica `config.py` per personalizzare:

```python
# Timeout richieste HTTP (secondi)
REQUEST_TIMEOUT = 15

# Pausa tra richieste (secondi)
DELAY_BETWEEN_REQUESTS = 2

# Profondità ricerca ricorsiva INAIL
INAIL_MAX_DEPTH = 2
```

### Modificare Pagine Iniziali INAIL

```python
# In config.py
INAIL_START_PAGES = [
    "https://www.inail.it/cs/internet/attivita/prevenzione-e-sicurezza.html",
    # Aggiungi altre pagine...
]
```

## 📝 Aggiungere Nuovi Documenti

### Per Normattiva

1. Vai su https://www.normattiva.it/ricerca/avanzata
2. Cerca il documento (es: "ponteggi")
3. Copia l'URL del documento (formato: `/uri-res/N2Ls?urn:nir:...`)
4. Aggiungi l'URL a `doc_urls.py`:

```python
NORMATIVE_URLS_FULL = [
    # ... documenti esistenti ...

    (
        "Titolo del documento",
        "urn:nir:...",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:...",
        "keyword"
    ),
]
```

5. Esegui: `python main.py --normattiva`

### Per INAIL

I documenti INAIL vengono trovati automaticamente tramite ricerca ricorsiva. Se vuoi aggiungere nuove pagine di partenza:

1. Modifica `INAIL_START_PAGES` in `config.py`
2. Esegui: `python main.py --inail`

## 🔧 Aggiungere Nuovi Scraper

Il sistema è progettato per essere facilmente estendibile. Per aggiungere un nuovo scraper:

### 1. Crea una Nuova Classe Scraper

Crea un file `scrapers/nuovo_scraper.py`:

```python
from typing import Dict
import config
from .base_scraper import BaseScraper

class NuovoScraper(BaseScraper):
    """Scraper per NuovaFonte."""

    def __init__(self):
        super().__init__(
            name="NUOVA_FONTE",
            output_dir=config.BASE_DIR / "nuova_fonte"
        )

    def scrape(self) -> Dict[str, int]:
        """Implementa la logica di scraping."""
        self.log_info("Inizio scraping...")

        # La tua logica qui...

        return self.get_stats()
```

### 2. Registra lo Scraper

In `scrapers/__init__.py`:

```python
from .nuovo_scraper import NuovoScraper

__all__ = ['BaseScraper', 'NormattivaScraper', 'InailScraper', 'NuovoScraper']
```

### 3. Usa lo Scraper in main.py

```python
from scrapers import NuovoScraper

# Nel main()
scrapers_to_run = [
    NormattivaScraper(),
    InailScraper(),
    NuovoScraper()  # Aggiungi qui
]
```

## 🏗️ Architettura

### Classe Base: BaseScraper

Fornisce:
- Gestione directory output
- Logging standardizzato (`log_info`, `log_success`, `log_error`)
- Statistiche (`downloaded_count`, `failed_count`)
- Delay tra richieste
- Metodo astratto `scrape()` da implementare

### Pattern Utilizzati

1. **Abstract Base Class (ABC)**: `BaseScraper` definisce l'interfaccia comune
2. **Dependency Injection**: Configurazione iniettata via `config.py`
3. **Single Responsibility**: Ogni classe ha un compito specifico
4. **DRY**: Funzioni comuni in `utils/helpers.py`

### Flusso di Esecuzione

```
main.py
  ↓
Parse argomenti
  ↓
Inizializza scrapers
  ↓
Per ogni scraper:
  - scraper.scrape()
    ↓
    - Trova documenti
    - Scarica documenti
    - Salva metadata
    - Aggiorna statistiche
  ↓
Stampa riepilogo finale
```

## 🛠️ Utility Disponibili

### helpers.py

```python
# Pulire nomi file
clean_filename(name: str) -> str

# Salvare metadata
save_metadata(filename: str, metadata: dict)

# Estrarre testo da HTML
extract_text_from_html(url: str, ...) -> str
```

## 📊 Statistiche

Ogni scraper traccia:
- Numero documenti scaricati con successo
- Numero errori
- Tempo di esecuzione (visibile nell'output)

## 🐛 Troubleshooting

### "Module not found"
```bash
# Assicurati che venv sia attivo
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows

# Reinstalla dipendenze
pip install -r requirements.txt
```

### "Connection timeout"
```bash
# Aumenta il timeout in config.py
REQUEST_TIMEOUT = 30
```

### "File già esistente"
I file già scaricati vengono saltati automaticamente. Per riscaricare:
```bash
# Elimina i file esistenti
rm -rf data/normativa/normattiva/*
rm -rf data/normativa/inail/*
```

## 📜 License

Questo progetto è per uso educativo e di ricerca.

## 🤝 Contribuire

Per contribuire:
1. Crea un nuovo scraper seguendo il pattern esistente
2. Aggiungi test se possibile
3. Documenta il codice con docstrings
4. Segui le convenzioni PEP 8

## 📞 Supporto

Per problemi o domande, apri un issue nel repository.

---

**Nota**: Rispetta i termini di servizio dei siti da cui scarichi documenti. Usa delay appropriati e non sovraccaricare i server.

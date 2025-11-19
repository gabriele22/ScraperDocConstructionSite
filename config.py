"""
Configurazione centrale per il sistema di scraping documenti normativi.
"""
from pathlib import Path
from typing import List, Dict

# ============================================================
# DIRECTORY
# ============================================================

BASE_DIR = Path("data/normativa")
NORMATTIVA_DIR = BASE_DIR / "normattiva"
INAIL_DIR = BASE_DIR / "inail"
MODULISTICA_DIR = BASE_DIR / "modulistica"
META_DIR = BASE_DIR / "metadata"

# Crea le directory se non esistono
for directory in [NORMATTIVA_DIR, INAIL_DIR, MODULISTICA_DIR, META_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# ============================================================
# HTTP SETTINGS
# ============================================================

DEFAULT_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

REQUEST_TIMEOUT = 15
DELAY_BETWEEN_REQUESTS = 2  # secondi

# ============================================================
# NORMATTIVA SETTINGS
# ============================================================

# Prova a caricare gli URL da doc_urls.py
try:
    from doc_urls import URLS_ONLY as NORMATIVE_URLS
    print(f"[CONFIG] Caricati {len(NORMATIVE_URLS)} URL da doc_urls.py")
except ImportError:
    # Fallback: documenti di default
    NORMATIVE_URLS: List[str] = [
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2001-06-06;380",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2006-04-12;163",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1994-08-19;626",
    ]
    print(f"[CONFIG] File doc_urls.py non trovato, uso {len(NORMATIVE_URLS)} URL di default")

# ============================================================
# INAIL SETTINGS
# ============================================================

INAIL_START_PAGES: List[str] = [
    "https://www.inail.it/cs/internet/attivita/ricerca-e-tecnologia/area-salute-sul-lavoro.html",
    "https://www.inail.it/cs/internet/comunicazione/pubblicazioni.html",
    "https://www.inail.it/cs/internet/attivita/prevenzione-e-sicurezza.html"
]

INAIL_MAX_DEPTH = 2  # Profondità massima ricerca ricorsiva

# ============================================================
# MODULISTICA EDILIZIA SETTINGS
# ============================================================

# URL dei portali regionali per la modulistica edilizia unificata
MODULISTICA_REGIONI: Dict = {
    "Lombardia": "https://www.regione.lombardia.it/wps/portal/istituzionale/HP/DettaglioRedazionale/servizi-e-informazioni/cittadini/casa-e-urbanistica/modulistica-edilizia-unificata-e-standardizzata/modulistica-edilizia-unificata-e-standardizzata",
    "Emilia-Romagna": "https://territorio.regione.emilia-romagna.it/suap-e-suap-edilizia/modulistica-unificata",
    "Toscana": "https://www.regione.toscana.it/-/modulistica-edilizia-e-paesaggistica",
    "Veneto": "https://www.regione.veneto.it/web/ambiente-e-territorio/modulistica",
    "Piemonte": "https://www.regione.piemonte.it/web/temi/ambiente-territorio/territorio/modulistica-edilizia-unificata-standardizzata",
    "Lazio": "https://www.regione.lazio.it/cittadini/urbanistica-casa/modulistica-edilizia",
}

# ============================================================
# LOGGING
# ============================================================

LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR

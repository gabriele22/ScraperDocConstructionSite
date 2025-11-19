"""
Scraper per documenti normativi da Normattiva.it
"""
import re
import time
from typing import Dict, List
from pathlib import Path

import config
from utils import clean_filename, save_metadata, extract_text_from_html
from .base_scraper import BaseScraper


class NormattivaScraper(BaseScraper):
    """
    Scraper per scaricare documenti normativi da Normattiva.it

    Utilizza una lista di URL predefiniti (da config o doc_urls.py)
    e scarica il testo completo di ogni documento seguendo
    automaticamente il link "visualizza atto intero".
    """

    def __init__(self, urls: List[str] = None):
        """
        Inizializza lo scraper Normattiva.

        Args:
            urls: Lista di URL da scaricare (default: da config)
        """
        super().__init__(name="NORMATTIVA", output_dir=config.NORMATTIVA_DIR)

        self.urls = urls if urls is not None else config.NORMATIVE_URLS

    def scrape(self) -> Dict[str, int]:
        """
        Esegue lo scraping dei documenti da Normattiva.

        Returns:
            Statistiche download
        """
        self.log_info(f"Inizio download di {len(self.urls)} documenti...")

        for url in self.urls:
            try:
                self._download_document(url)
                self.delay()
            except Exception as e:
                self.log_error(f"Errore durante il download: {e}")
                self.failed_count += 1

        return self.get_stats()

    def _download_document(self, url: str) -> None:
        """
        Scarica un singolo documento da Normattiva.

        Args:
            url: URL del documento da scaricare
        """
        self.log_info(f"Scarico: {url}")

        # Estrai titolo dall'URN
        title = self._extract_title_from_url(url)
        filename = clean_filename(title)
        file_path = self.output_dir / f"{filename}.txt"

        # Salta se già esiste
        if file_path.exists():
            self.log_warning(f"File già esistente: {filename}.txt (skip)")
            return

        # Scarica il testo completo
        text = extract_text_from_html(
            url,
            selector=None,
            headers=config.DEFAULT_HEADERS,
            follow_full_act=True
        )

        # Verifica che ci sia contenuto
        if not text or len(text) < 500:
            self.log_warning(
                f"Contenuto insufficiente ({len(text) if text else 0} caratteri)"
            )
            self.failed_count += 1
            return

        # Salva il documento
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text)

        self.log_success(f"Salvato: {filename}.txt ({len(text):,} caratteri)")

        # Salva metadata
        metadata = {
            "fonte": "Normattiva",
            "titolo": title,
            "url": url,
            "data_download": time.strftime("%Y-%m-%d %H:%M:%S"),
            "num_caratteri": len(text)
        }
        save_metadata(filename, metadata)

        self.downloaded_count += 1

    def _extract_title_from_url(self, url: str) -> str:
        """
        Estrae un titolo leggibile dall'URN contenuto nell'URL.

        Args:
            url: URL del documento

        Returns:
            Titolo estratto
        """
        # Pattern per estrarre tipo, data e numero dall'URN
        # Esempio: urn:nir:stato:decreto.legislativo:2008-04-09;81
        urn_match = re.search(
            r'urn:nir:.*?:([^:]+):(\d{4}-\d{2}-\d{2});(\d+)',
            url
        )

        if urn_match:
            tipo, data, numero = urn_match.groups()
            # Sostituisci i punti con underscore per il filename
            tipo_clean = tipo.replace('.', '_')
            return f"{tipo_clean}_{data}_{numero}"
        else:
            # Fallback generico
            return "documento_normattiva"

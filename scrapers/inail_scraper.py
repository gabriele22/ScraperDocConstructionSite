"""
Scraper per documenti PDF da INAIL.it
"""
import time
import requests
from typing import Dict, List, Set
from pathlib import Path
from urllib.parse import urljoin
from bs4 import BeautifulSoup

import config
from utils import clean_filename, save_metadata
from .base_scraper import BaseScraper


class InailScraper(BaseScraper):
    """
    Scraper per scaricare PDF da INAIL.it

    Effettua una ricerca ricorsiva a partire da pagine predefinite,
    esplorando sotto-pagine rilevanti fino a una certa profondità
    e scaricando tutti i PDF trovati.
    """

    def __init__(
        self,
        start_pages: List[str] = None,
        max_depth: int = None
    ):
        """
        Inizializza lo scraper INAIL.

        Args:
            start_pages: Pagine iniziali da cui partire (default: da config)
            max_depth: Profondità massima ricerca ricorsiva (default: da config)
        """
        super().__init__(name="INAIL", output_dir=config.INAIL_DIR)

        self.start_pages = start_pages if start_pages is not None else config.INAIL_START_PAGES
        self.max_depth = max_depth if max_depth is not None else config.INAIL_MAX_DEPTH

    def scrape(self) -> Dict[str, int]:
        """
        Esegue lo scraping dei PDF da INAIL.

        Returns:
            Statistiche download
        """
        self.log_info("Inizio ricerca ricorsiva dei PDF...")

        # Trova tutti i PDF
        all_pdfs = set()

        for page in self.start_pages:
            self.log_info(f"Esploro: {page}")
            pdfs = self._find_pdfs_recursive(page)
            all_pdfs.update(pdfs)
            self.delay(1)

        self.log_info(f"Trovati {len(all_pdfs)} PDF unici\n")

        # Scarica i PDF
        for i, pdf_url in enumerate(all_pdfs, 1):
            try:
                self._download_pdf(pdf_url, i, len(all_pdfs))
                self.delay()
            except Exception as e:
                self.log_error(f"Errore download {pdf_url}: {e}")
                self.failed_count += 1

        return self.get_stats()

    def _find_pdfs_recursive(
        self,
        url: str,
        visited: Set[str] = None,
        current_depth: int = 0
    ) -> List[str]:
        """
        Trova ricorsivamente tutti i link PDF a partire da una pagina.

        Args:
            url: URL della pagina da esplorare
            visited: Set di URL già visitati
            current_depth: Profondità corrente della ricorsione

        Returns:
            Lista di URL ai PDF trovati
        """
        if visited is None:
            visited = set()

        # Condizioni di stop
        if current_depth >= self.max_depth or url in visited:
            return []

        visited.add(url)
        pdf_links = []

        try:
            resp = requests.get(
                url,
                timeout=config.REQUEST_TIMEOUT,
                headers=config.DEFAULT_HEADERS
            )

            if resp.status_code != 200:
                return []

            soup = BeautifulSoup(resp.text, "html.parser")

            # Trova PDF diretti
            for link in soup.select("a[href$='.pdf']"):
                href = link.get("href")
                if href:
                    full_url = urljoin(url, href)
                    if full_url not in pdf_links:
                        pdf_links.append(full_url)

            # Trova sotto-pagine rilevanti (solo se non siamo al massimo della profondità)
            if current_depth < self.max_depth - 1:
                # Selettori per link rilevanti
                relevant_selectors = [
                    "a[href*='pubblicazioni']",
                    "a[href*='documenti']",
                    "a[href*='prevenzione']",
                    "a[href*='cantieri']"
                ]

                for selector in relevant_selectors:
                    for link in soup.select(selector):
                        href = link.get("href")

                        if href and not href.endswith('.pdf'):
                            full_url = urljoin(url, href)

                            # Esplora solo link INAIL non ancora visitati
                            if (full_url.startswith("https://www.inail.it") and
                                full_url not in visited):
                                sub_pdfs = self._find_pdfs_recursive(
                                    full_url,
                                    visited,
                                    current_depth + 1
                                )
                                pdf_links.extend(sub_pdfs)

        except Exception as e:
            self.log_warning(f"Errore esplorazione {url}: {e}")

        return pdf_links

    def _download_pdf(self, url: str, index: int, total: int) -> None:
        """
        Scarica un singolo PDF.

        Args:
            url: URL del PDF
            index: Indice corrente
            total: Numero totale di PDF da scaricare
        """
        filename = clean_filename(Path(url).stem)
        file_path = self.output_dir / f"{filename}.pdf"

        # Skip se già esiste
        if file_path.exists():
            self.log_warning(
                f"[{index}/{total}] File già esistente: {filename}.pdf (skip)"
            )
            return

        self.log_info(f"[{index}/{total}] Scarico: {Path(url).name}")

        # Scarica il PDF
        resp = requests.get(
            url,
            timeout=config.REQUEST_TIMEOUT * 2,  # PDF possono essere grandi
            headers=config.DEFAULT_HEADERS
        )

        # Verifica che sia un PDF valido
        if resp.status_code == 200 and resp.content[:4] == b'%PDF':
            with open(file_path, "wb") as f:
                f.write(resp.content)

            self.log_success(
                f"Salvato: {filename}.pdf ({len(resp.content):,} bytes)"
            )

            # Salva metadata
            metadata = {
                "fonte": "INAIL",
                "url": url,
                "filename": f"{filename}.pdf",
                "data_download": time.strftime("%Y-%m-%d %H:%M:%S"),
                "size_bytes": len(resp.content)
            }
            save_metadata(filename, metadata)

            self.downloaded_count += 1
        else:
            self.log_error("File non valido o inaccessibile")
            self.failed_count += 1

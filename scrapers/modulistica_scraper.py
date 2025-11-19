"""
Scraper per la Modulistica Edilizia Unificata dai portali regionali e nazionali.

Scarica documenti come CILA, SCIA, PdC (Permesso di Costruire) da diverse fonti:
- Regione Emilia-Romagna
- Regione Lombardia
- Certifico (modulistica nazionale aggiornata al Decreto Salva Casa)
"""
import time
import requests
from typing import Dict, List, Tuple
from pathlib import Path
from urllib.parse import urljoin
from bs4 import BeautifulSoup

import config
from utils import clean_filename, save_metadata
from .base_scraper import BaseScraper


class ModulisticaScraper(BaseScraper):
    """
    Scraper per scaricare la Modulistica Edilizia Unificata (CILA, SCIA, PdC)
    dai portali regionali e istituzionali.

    Supporta diverse strategie di scraping in base alla fonte:
    - bs_simple_pdf: Estrazione semplice di link PDF
    - bs_lombardia: Estrazione specifica per portale Lombardia (JSF)
    - bs_certifico_table: Estrazione da tabelle di Certifico
    """

    def __init__(self):
        """
        Inizializza lo scraper Modulistica.
        """
        super().__init__(name="MODULISTICA", output_dir=config.MODULISTICA_DIR)

        # Lista di pagine "indice" da cui estrarre i link ai file
        self.start_pages: List[Dict[str, str]] = [
            {
                "source_name": "Regione Emilia-Romagna",
                "url": "https://territorio.regione.emilia-romagna.it/codice-territorio/modulistica-unificata-regionale/modulistica-aggiornata-alla-lr-14-2020",
                "strategy": "bs_simple_pdf"
            },
            {
                "source_name": "Regione Lombardia",
                "url": "https://www.procedimenti.servizirl.it/procedimenti/html/public/home.jsf?target=https://www.procedimenti.servizirl.it/procedimenti/html/public/servizio/Ambito_2/edilizia",
                "strategy": "bs_lombardia"  # Pagina JSF, tentativo con BS
            },
            {
                "source_name": "Nazionale (Certifico - Accordo Salva Casa)",
                "url": "https://www.certifico.com/costruzioni/news-costruzioni/nuova-modulistica-edilizia-aggiornata-al-decreto-salva-casa",
                "strategy": "bs_certifico_table"
            }
        ]

    def scrape(self) -> Dict[str, int]:
        """
        Esegue lo scraping delle pagine di partenza per trovare e scaricare
        i moduli PDF/DOC.

        Returns:
            Statistiche download: {'downloaded': int, 'failed': int}
        """
        self.log_info(f"Inizio scraping Modulistica Unificata. Directory: {self.output_dir}")

        for page_info in self.start_pages:
            self.log_info(f"\n{'='*60}")
            self.log_info(f"Fonte: {page_info['source_name']}")
            self.log_info(f"URL: {page_info['url']}")
            self.log_info(f"Strategia: {page_info['strategy']}")
            self.log_info(f"{'='*60}")

            try:
                response = requests.get(
                    page_info['url'],
                    headers=config.DEFAULT_HEADERS,
                    timeout=config.REQUEST_TIMEOUT
                )

                if response.status_code != 200:
                    self.log_error(
                        f"Impossibile accedere a {page_info['url']} "
                        f"(Status: {response.status_code})"
                    )
                    self.failed_count += 1
                    continue

                soup = BeautifulSoup(response.text, 'html.parser')

                # Trova i link ai file in base alla strategia
                file_links = self._extract_links(
                    soup,
                    page_info['strategy'],
                    page_info['url']
                )

                self.log_info(f"Trovati {len(file_links)} link candidati.")

                for i, (file_url, link_text) in enumerate(file_links, 1):
                    self._download_file(
                        file_url,
                        link_text,
                        page_info['source_name'],
                        i,
                        len(file_links)
                    )
                    self.delay()

            except Exception as e:
                self.log_error(f"Errore durante lo scraping di {page_info['url']}: {e}")
                self.failed_count += 1

        return self.get_stats()

    def _extract_links(
        self,
        soup: BeautifulSoup,
        strategy: str,
        base_url: str
    ) -> List[Tuple[str, str]]:
        """
        Estrae i link in base alla strategia specifica della pagina.

        Args:
            soup: Oggetto BeautifulSoup della pagina
            strategy: Nome della strategia da usare
            base_url: URL base per risolvere link relativi

        Returns:
            Lista di tuple (url_file, testo_link)
        """
        links = []

        if strategy == "bs_simple_pdf":
            # (Emilia-Romagna) Cerca tutti i link che terminano con .pdf
            self.log_info("Strategia: Estrazione semplice di link PDF")
            for a in soup.find_all('a', href=True):
                href = a.get('href', '')
                if href.endswith('.pdf') or '/@@download/file' in href:
                    full_url = urljoin(base_url, href)
                    link_text = a.get_text(strip=True) or Path(href).stem
                    links.append((full_url, link_text))

        elif strategy == "bs_lombardia":
            # (Lombardia) Cerca link che contengono parole chiave rilevanti
            self.log_info("Strategia: Estrazione per Lombardia (JSF)")
            keywords = ["Modulo", "Relazione", "Comunicazione", "Segnalazione"]
            for a in soup.find_all('a', href=True):
                link_text = a.get_text(strip=True)
                href = a.get('href', '')

                if any(kw in link_text for kw in keywords):
                    if href.endswith('.pdf') or '.jsf' in href:
                        # Nota: i link .jsf potrebbero portare a un download
                        full_url = urljoin(base_url, href)
                        links.append((full_url, link_text))

        elif strategy == "bs_certifico_table":
            # (Certifico) Cerca link specifici nella tabella
            self.log_info("Strategia: Estrazione da tabelle Certifico")
            keywords = [
                "A. Modifiche", "B. Modifiche", "C. Modifiche", "D. Modifiche",
                "CILA", "SCIA", "Permesso di Costruire"
            ]
            for a in soup.find_all('a', href=True):
                link_text = a.get_text(strip=True)
                href = a.get('href', '')

                if any(kw in link_text for kw in keywords):
                    if href.endswith('.pdf') or href.endswith('.docx') or href.endswith('.doc'):
                        full_url = urljoin(base_url, href)
                        links.append((full_url, link_text))

        # Rimuovi duplicati mantenendo l'ordine
        unique_links = list(dict.fromkeys(links))
        return unique_links

    def _download_file(
        self,
        file_url: str,
        link_text: str,
        source_name: str,
        index: int,
        total: int
    ) -> None:
        """
        Scarica un singolo file.

        Args:
            file_url: URL del file da scaricare
            link_text: Testo descrittivo del link
            source_name: Nome della fonte
            index: Indice corrente
            total: Totale file da scaricare
        """
        try:
            # Pulisci il nome del file
            filename_base = clean_filename(link_text)

            # Tenta di estrarre l'estensione dall'URL
            try:
                # Rimuovi query string
                clean_url = file_url.split('?')[0]
                ext = Path(clean_url).suffix

                if ext not in ['.pdf', '.doc', '.docx', '.odt']:
                    ext = '.pdf'  # Default
            except Exception:
                ext = '.pdf'  # Default

            # Assicura che l'estensione non sia duplicata
            if filename_base.endswith(ext):
                filename = f"{filename_base}"
            else:
                filename = f"{filename_base}{ext}"

            file_path = self.output_dir / filename

            # Skip se già esistente
            if file_path.exists():
                self.log_warning(
                    f"[{index}/{total}] File già esistente: {filename} (skip)"
                )
                return

            self.log_info(f"[{index}/{total}] Download: {link_text[:60]}...")

            # Scarica il file
            r = requests.get(
                file_url,
                headers=config.DEFAULT_HEADERS,
                timeout=config.REQUEST_TIMEOUT * 2,
                allow_redirects=True
            )

            if r.status_code == 200:
                # Validazione minima del content-type
                content_type = r.headers.get('Content-Type', '').lower()

                valid_types = [
                    'application/pdf',
                    'application/octet-stream',
                    'application/msword',
                    'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
                ]

                if any(vt in content_type for vt in valid_types) or len(r.content) > 1000:
                    # Salva il file
                    with open(file_path, "wb") as f:
                        f.write(r.content)

                    self.log_success(
                        f"Salvato: {filename} ({len(r.content):,} bytes)"
                    )

                    # Salva metadata
                    metadata = {
                        "fonte": source_name,
                        "titolo_originale": link_text,
                        "url_download": file_url,
                        "filename_salvato": filename,
                        "data_download": time.strftime("%Y-%m-%d %H:%M:%S"),
                        "file_size_bytes": len(r.content),
                        "content_type": content_type
                    }
                    save_metadata(filename_base, metadata)

                    self.downloaded_count += 1
                else:
                    self.log_error(
                        f"Download fallito (Content-Type non valido: {content_type})"
                    )
                    self.failed_count += 1
            else:
                self.log_error(f"Download fallito (Status: {r.status_code})")
                self.failed_count += 1

        except Exception as e:
            self.log_error(f"Errore critico durante download di {file_url}: {e}")
            self.failed_count += 1

"""
Classe base astratta per tutti gli scraper.
"""
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Optional
import time

import config


class BaseScraper(ABC):
    """
    Classe base astratta per implementare scraper di documenti.

    Ogni scraper deve implementare il metodo `scrape()` che esegue
    il download dei documenti.
    """

    def __init__(self, name: str, output_dir: Path):
        """
        Inizializza lo scraper.

        Args:
            name: Nome identificativo dello scraper
            output_dir: Directory dove salvare i documenti scaricati
        """
        self.name = name
        self.output_dir = output_dir
        self.downloaded_count = 0
        self.failed_count = 0

        # Assicura che la directory esista
        self.output_dir.mkdir(parents=True, exist_ok=True)

    @abstractmethod
    def scrape(self) -> Dict[str, int]:
        """
        Esegue lo scraping dei documenti.

        Returns:
            Dizionario con statistiche: {'downloaded': int, 'failed': int}
        """
        pass

    def log_info(self, message: str) -> None:
        """Stampa un messaggio informativo."""
        print(f"[{self.name}] {message}")

    def log_success(self, message: str) -> None:
        """Stampa un messaggio di successo."""
        print(f"[{self.name}] ✓ {message}")

    def log_warning(self, message: str) -> None:
        """Stampa un warning."""
        print(f"[{self.name}] ⚠ {message}")

    def log_error(self, message: str) -> None:
        """Stampa un errore."""
        print(f"[{self.name}] ✗ {message}")

    def delay(self, seconds: Optional[float] = None) -> None:
        """
        Pausa per evitare di sovraccaricare i server.

        Args:
            seconds: Secondi di pausa (default: da config)
        """
        if seconds is None:
            seconds = config.DELAY_BETWEEN_REQUESTS
        time.sleep(seconds)

    def get_stats(self) -> Dict[str, int]:
        """
        Restituisce le statistiche dello scraper.

        Returns:
            Dizionario con contatori
        """
        return {
            'downloaded': self.downloaded_count,
            'failed': self.failed_count
        }

    def print_summary(self) -> None:
        """Stampa un riepilogo delle operazioni."""
        print(f"\n{'=' * 60}")
        print(f"{self.name} - RIEPILOGO")
        print(f"{'=' * 60}")
        print(f"✓ Documenti scaricati: {self.downloaded_count}")
        print(f"✗ Errori: {self.failed_count}")
        print(f"{'=' * 60}\n")

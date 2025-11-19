#!/usr/bin/env python3
"""
Sistema di Scraping Documenti Normativi per Edilizia e Sicurezza

Orchestratore centrale per il download di documenti da diverse fonti:
- Normattiva.it: Testi di legge completi
- INAIL.it: Pubblicazioni e guide in PDF
- Modulistica Regionale: CILA, SCIA, PdC dai portali regionali

Utilizzo:
    python main.py [opzioni]

Opzioni:
    --normattiva    Scarica solo da Normattiva
    --inail         Scarica solo da INAIL
    --modulistica   Scarica solo modulistica edilizia regionale
    --all          Scarica da tutte le fonti (default)

Esempi:
    python main.py                  # Scarica da tutte le fonti
    python main.py --normattiva     # Solo Normattiva
    python main.py --inail          # Solo INAIL
    python main.py --modulistica    # Solo modulistica regionale
"""

import argparse
import sys
from typing import List

from scrapers import NormattivaScraper, InailScraper, ModulisticaScraper, BaseScraper


def print_header():
    """Stampa l'intestazione del programma."""
    print("=" * 70)
    print("SISTEMA DI SCRAPING DOCUMENTI NORMATIVI")
    print("Edilizia, Sicurezza sul Lavoro e Cantieri")
    print("=" * 70)
    print()


def print_footer(total_downloaded: int, total_failed: int):
    """
    Stampa il riepilogo finale.

    Args:
        total_downloaded: Totale documenti scaricati
        total_failed: Totale errori
    """
    print("\n" + "=" * 70)
    print("RIEPILOGO FINALE")
    print("=" * 70)
    print(f"✓ Totale documenti scaricati: {total_downloaded}")
    print(f"✗ Totale errori: {total_failed}")
    print("=" * 70)
    print("\nI documenti sono pronti per la fase RAG.")
    print()


def run_scrapers(scrapers: List[BaseScraper]) -> dict:
    """
    Esegue una lista di scraper in sequenza.

    Args:
        scrapers: Lista di istanze di scraper da eseguire

    Returns:
        Dizionario con statistiche totali
    """
    total_stats = {
        'downloaded': 0,
        'failed': 0
    }

    for scraper in scrapers:
        print(f"\n{'=' * 70}")
        print(f"AVVIO SCRAPER: {scraper.name}")
        print(f"{'=' * 70}\n")

        try:
            stats = scraper.scrape()

            total_stats['downloaded'] += stats['downloaded']
            total_stats['failed'] += stats['failed']

            scraper.print_summary()

        except Exception as e:
            print(f"\n[ERRORE CRITICO] {scraper.name}: {e}")
            import traceback
            traceback.print_exc()

    return total_stats


def parse_arguments():
    """
    Parsing degli argomenti da linea di comando.

    Returns:
        Namespace con gli argomenti parsati
    """
    parser = argparse.ArgumentParser(
        description="Scraping documenti normativi per edilizia e sicurezza",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Esempi:
  %(prog)s                  # Scarica da tutte le fonti
  %(prog)s --normattiva     # Solo Normattiva
  %(prog)s --inail          # Solo INAIL
  %(prog)s --modulistica    # Solo modulistica regionale

Per aggiungere nuovi documenti a Normattiva, modifica il file doc_urls.py
        """
    )

    parser.add_argument(
        '--normattiva',
        action='store_true',
        help='Scarica solo documenti da Normattiva.it'
    )

    parser.add_argument(
        '--inail',
        action='store_true',
        help='Scarica solo documenti da INAIL.it'
    )

    parser.add_argument(
        '--modulistica',
        action='store_true',
        help='Scarica solo modulistica edilizia regionale'
    )

    parser.add_argument(
        '--all',
        action='store_true',
        help='Scarica da tutte le fonti (default)'
    )

    return parser.parse_args()


def main():
    """Funzione principale."""
    args = parse_arguments()

    print_header()

    # Determina quali scraper eseguire
    scrapers_to_run = []

    # Se nessun flag è specificato, o se --all è specificato, usa tutti
    if not (args.normattiva or args.inail or args.modulistica) or args.all:
        scrapers_to_run = [
            NormattivaScraper(),
            InailScraper(),
            ModulisticaScraper()
        ]
    else:
        if args.normattiva:
            scrapers_to_run.append(NormattivaScraper())
        if args.inail:
            scrapers_to_run.append(InailScraper())
        if args.modulistica:
            scrapers_to_run.append(ModulisticaScraper())

    # Esegui gli scraper
    total_stats = run_scrapers(scrapers_to_run)

    # Stampa riepilogo finale
    print_footer(
        total_downloaded=total_stats['downloaded'],
        total_failed=total_stats['failed']
    )

    # Exit code basato sugli errori
    return 0 if total_stats['failed'] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

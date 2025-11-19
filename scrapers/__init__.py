"""Modulo scrapers per il download di documenti normativi."""

from .base_scraper import BaseScraper
from .normattiva_scraper import NormattivaScraper
from .inail_scraper import InailScraper
from .modulistica_scraper import ModulisticaScraper

__all__ = ['BaseScraper', 'NormattivaScraper', 'InailScraper', 'ModulisticaScraper']

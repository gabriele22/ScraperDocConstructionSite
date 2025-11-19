"""
Funzioni di utilità comuni per tutti gli scraper.
"""
import re
import json
import requests
from pathlib import Path
from typing import Optional, Dict
from bs4 import BeautifulSoup

import config


def clean_filename(name: str, max_length: int = 100) -> str:
    """
    Rimuove caratteri non validi dai nomi file.

    Args:
        name: Nome del file da pulire
        max_length: Lunghezza massima del nome (default: 100)

    Returns:
        Nome file pulito e valido
    """
    cleaned = re.sub(r"[^a-zA-Z0-9_\-]", "_", name)
    return cleaned[:max_length]


def save_metadata(filename: str, metadata: Dict, meta_dir: Path = None) -> None:
    """
    Salva i metadati in formato JSON.

    Args:
        filename: Nome base del file (senza estensione)
        metadata: Dizionario con i metadati da salvare
        meta_dir: Directory dove salvare i metadata (default: da config)
    """
    if meta_dir is None:
        meta_dir = config.META_DIR

    meta_path = meta_dir / f"{filename}.json"

    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)


def extract_text_from_html(
    url: str,
    selector: Optional[str] = None,
    headers: Optional[Dict] = None,
    follow_full_act: bool = True,
    session: Optional[requests.Session] = None
) -> Optional[str]:
    """
    Scarica e estrae testo da una pagina HTML.

    Per Normattiva, se follow_full_act=True, segue automaticamente
    il link "visualizza atto intero" per ottenere il documento completo.

    Args:
        url: URL della pagina da scaricare
        selector: Selettore CSS per estrarre una parte specifica (opzionale)
        headers: Headers HTTP personalizzati (opzionale)
        follow_full_act: Se True, cerca e segue il link "visualizza atto intero"
        session: Sessione requests esistente (opzionale)

    Returns:
        Testo estratto o None in caso di errore
    """
    if headers is None:
        headers = config.DEFAULT_HEADERS

    if session is None:
        session = requests.Session()

    try:
        # Step 1: Scarica la pagina principale
        resp = session.get(url, timeout=config.REQUEST_TIMEOUT, headers=headers)

        if resp.status_code != 200:
            print(f"[ERRORE] Impossibile accedere a {url} - Status: {resp.status_code}")
            return None

        soup = BeautifulSoup(resp.text, "html.parser")

        # Step 2: Per Normattiva, cerca il link "visualizza atto intero"
        if follow_full_act:
            visualizza_link = soup.find(
                'a',
                string=lambda s: s and 'visualizza atto intero' in s.lower()
            )

            if visualizza_link:
                href = visualizza_link.get('href')
                if href:
                    # Costruisci URL completo
                    full_url = (
                        f"https://www.normattiva.it{href}"
                        if href.startswith('/')
                        else href
                    )

                    print(f"  → Seguendo link atto intero...")

                    # Scarica l'atto completo
                    resp = session.get(
                        full_url,
                        timeout=config.REQUEST_TIMEOUT,
                        headers=headers
                    )

                    if resp.status_code == 200:
                        soup = BeautifulSoup(resp.text, "html.parser")
                    else:
                        print(
                            f"  [WARN] Link atto intero non accessibile "
                            f"(status {resp.status_code}), uso pagina normale"
                        )

        # Step 3: Estrai il testo
        if selector:
            node = soup.select_one(selector)
            text = node.get_text("\n", strip=True) if node else ""
        else:
            text = soup.get_text("\n", strip=True)

        return text if text else None

    except Exception as e:
        print(f"[ERRORE] Errore nell'estrazione da {url}: {e}")
        return None

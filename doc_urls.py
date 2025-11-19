"""
URLs dei documenti normativi per edilizia e sicurezza cantieri
Aggiornare manualmente questa lista con nuovi documenti rilevanti
"""

# Lista completa con metadata (titolo, URN, URL, keyword)
NORMATIVE_URLS_FULL = [
    # === DOCUMENTI FONDAMENTALI ===
    (
        "D.Lgs. 81/2008 - Testo Unico Sicurezza Lavoro",
        "urn:nir:stato:decreto.legislativo:2008-04-09;81",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81",
        "sicurezza"
    ),
    (
        "DPR 380/2001 - Testo Unico Edilizia",
        "urn:nir:presidente.repubblica:decreto:2001-06-06;380",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2001-06-06;380",
        "edilizia"
    ),
    (
        "D.Lgs. 163/2006 - Codice Appalti (abrogato ma storico)",
        "urn:nir:stato:decreto.legislativo:2006-04-12;163",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2006-04-12;163",
        "appalti"
    ),
    (
        "D.Lgs. 626/1994 - Sicurezza Lavoro (storico)",
        "urn:nir:stato:decreto.legislativo:1994-08-19;626",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1994-08-19;626",
        "sicurezza"
    ),

    # === DECRETO-LEGGE 5 Ottobre 1993, n. 398 (dal tuo screenshot) ===
    (
        "DECRETO-LEGGE 5 Ottobre 1993, n. 398",
        "urn:nir:stato:decreto.legge:1993-10-05;398",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:1993-10-05;398",
        "edilizia"
    ),

    # === ALTRI DECRETI RILEVANTI PER EDILIZIA ===
    (
        "D.Lgs. 50/2016 - Nuovo Codice Appalti",
        "urn:nir:stato:decreto.legislativo:2016-04-18;50",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2016-04-18;50",
        "appalti"
    ),
    (
        "DPR 207/2010 - Regolamento Appalti",
        "urn:nir:presidente.repubblica:decreto:2010-10-05;207",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2010-10-05;207",
        "appalti"
    ),
    (
        "D.Lgs. 106/2009 - Modifiche D.Lgs 81/2008",
        "urn:nir:stato:decreto.legislativo:2009-08-03;106",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2009-08-03;106",
        "sicurezza"
    ),
    (
        "DPR 222/2003 - Regolamento Cantieri Temporanei",
        "urn:nir:presidente.repubblica:decreto:2003-07-03;222",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2003-07-03;222",
        "cantieri"
    ),
    (
        "D.Lgs. 494/1996 - Cantieri Temporanei (storico)",
        "urn:nir:stato:decreto.legislativo:1996-08-14;494",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1996-08-14;494",
        "cantieri"
    ),

    # === DPI E ATTREZZATURE ===
    (
        "D.Lgs. 17/2010 - Macchine",
        "urn:nir:stato:decreto.legislativo:2010-01-27;17",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2010-01-27;17",
        "DPI"
    ),
    (
        "D.Lgs. 475/1992 - DPI (storico)",
        "urn:nir:stato:decreto.legislativo:1992-12-04;475",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1992-12-04;475",
        "DPI"
    ),

    # === COORDINAMENTO SICUREZZA ===
    (
        "D.M. 22 Gennaio 2008 n. 37 - Impianti",
        "urn:nir:ministero.sviluppo.economico:decreto:2008-01-22;37",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:ministero.sviluppo.economico:decreto:2008-01-22;37",
        "impianti"
    ),
    (
        "Legge 1086/1971 - Strutture in cemento armato",
        "urn:nir:stato:legge:1971-11-05;1086",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1971-11-05;1086",
        "strutture"
    ),
    (
        "Legge 64/1974 - Costruzioni in zona sismica",
        "urn:nir:stato:legge:1974-02-02;64",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1974-02-02;64",
        "strutture"
    ),

    # === AMIANTO ===
    (
        "Legge 257/1992 - Amianto - Normativa storica",
        "urn:nir:stato:legge:1992-03-27;257",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1992-03-27;257",
        "amianto"
    ),
    (
        "D.M. 248/2004 - Regolamento discariche per amianto",
        "urn:nir:ministero.ambiente.e.tutela.territorio:decreto:2004-07-29;248",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:ministero.ambiente.e.tutela.territorio:decreto:2004-07-29;248",
        "amianto"
    ),

    # === PREVENZIONE INCENDI ===
    (
        "DPR 40/2013 - Nuove regole prevenzione incendi",
        "urn:nir:presidente.repubblica:decreto:2013-04-05;40",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2013-04-05;40",
        "antincendio"
    ),
    (
        "DPR 689/1959 - Attività soggette a controlli prevenzione incendi",
        "urn:nir:presidente.repubblica:decreto:1959-05-26;689",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1959-05-26;689",
        "antincendio"
    ),
    (
        "D.M. 246/1987 - Norme sicurezza antincendio edifici abitazione",
        "urn:nir:ministero.interno:decreto:1987-05-16;246",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:ministero.interno:decreto:1987-05-16;246",
        "antincendio"
    ),
    (
        "D.Lgs. 127/2018 - Disposizioni integrative prevenzione incendi",
        "urn:nir:stato:decreto.legislativo:2018-10-06;127",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2018-10-06;127",
        "antincendio"
    ),

    # === ESPLOSIVI ===
    (
        "D.L. 1274/1956 - Materie esplodenti e armi",
        "urn:nir:stato:decreto.legge:1956-11-22;1274",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:1956-11-22;1274",
        "esplosivi"
    ),
    (
        "D.Lgs. 85/2016 - Apparecchi atmosfere potenzialmente esplosive",
        "urn:nir:stato:decreto.legislativo:2016-05-19;85",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2016-05-19;85",
        "esplosivi"
    ),

    # === RUMORE ===
    (
        "D.Lgs. 194/2005 - Rumore ambientale",
        "urn:nir:stato:decreto.legislativo:2005-08-19;194",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-08-19;194",
        "rumore"
    ),
    (
        "DPR 142/2004 - Rumore infrastrutture stradali",
        "urn:nir:presidente.repubblica:decreto:2004-03-30;142",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2004-03-30;142",
        "rumore"
    ),
    (
        "D.Lgs. 277/1991 - Rumore nei luoghi di lavoro (storico)",
        "urn:nir:stato:decreto.legislativo:1991-08-15;277",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1991-08-15;277",
        "rumore"
    ),

    # === VIBRAZIONI ===
    (
        "D.Lgs. 187/2005 - Esposizione a vibrazioni meccaniche",
        "urn:nir:stato:decreto.legislativo:2005-08-19;187",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-08-19;187",
        "vibrazioni"
    ),

    # === RISCHIO ELETTRICO E IMPIANTI ===
    (
        "D.M. 37/2008 - Impianti elettrici negli edifici (già incluso)",
        "urn:nir:ministero.sviluppo.economico:decreto:2008-01-22;37",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:ministero.sviluppo.economico:decreto:2008-01-22;37",
        "impianti"
    ),
    (
        "D.Lgs. 86/2016 - Attrezzature elettriche bassa tensione",
        "urn:nir:stato:decreto.legislativo:2016-05-19;86",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2016-05-19;86",
        "elettrico"
    ),

    # === SUBAPPALTO E APPALTI ===
    (
        "D.Lgs. 36/2023 - Nuovo Codice Contratti Pubblici",
        "urn:nir:stato:decreto.legislativo:2023-03-31;36",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36",
        "appalti"
    ),
    (
        "D.L. 32/2019 - Sblocca Cantieri",
        "urn:nir:stato:decreto.legge:2019-04-18;32",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2019-04-18;32",
        "cantieri"
    ),

    # === SCAVI E CANTIERI ===
    (
        "DPR 120/2017 - Regolamento appalti nei settori speciali",
        "urn:nir:presidente.repubblica:decreto:2017-06-13;120",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2017-06-13;120",
        "appalti"
    ),

    # === BARRIERE ARCHITETTONICHE E ACCESSIBILITÀ ===
    (
        "Legge 13/1989 - Superamento barriere architettoniche edifici privati",
        "urn:nir:stato:legge:1989-01-09;13",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1989-01-09;13",
        "barriere-architettoniche"
    ),
    (
        "D.M. 236/1989 - Prescrizioni tecniche accessibilità edifici",
        "urn:nir:ministero.lavori.pubblici:decreto:1989-06-14;236",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:ministero.lavori.pubblici:decreto:1989-06-14;236",
        "barriere-architettoniche"
    ),
    (
        "DPR 503/1996 - Eliminazione barriere architettoniche edifici pubblici",
        "urn:nir:presidente.repubblica:decreto:1996-07-24;503",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1996-07-24;503",
        "barriere-architettoniche"
    ),

    # === EFFICIENZA ENERGETICA EDIFICI ===
    (
        "D.Lgs. 192/2005 - Prestazione energetica edifici",
        "urn:nir:stato:decreto.legislativo:2005-08-19;192",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-08-19;192",
        "energia"
    ),
    (
        "D.Lgs. 48/2020 - Miglioramento prestazione energetica edifici",
        "urn:nir:stato:decreto.legislativo:2020-06-10;48",
        "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2020-06-10;48",
        "energia"
    ),
]

# Lista semplice degli URL (per compatibilità con scraperNormattivaInail.py)
URLS_ONLY = [url for _, _, url, _ in NORMATIVE_URLS_FULL]

# Nota: Per aggiungere altri documenti, cerca su https://www.normattiva.it/ricerca/avanzata
# e aggiungi l'URL completo alla lista sopra

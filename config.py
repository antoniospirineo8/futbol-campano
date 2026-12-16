import os

# Legge i codici in sicurezza dai GitHub Secrets
TOKEN = os.environ.get("TOKEN", "")
CHAT_ID = os.environ.get("CHAT_ID", "")

# Ignora qualsiasi articolo più vecchio di 12 ore
ORE_MASSIME_NOTIZIA = 12

# Parole chiave che identificano mercato, comunicati, panchine e movimenti societari
PAROLE_CHIAVE_MERCATO = [
    "ufficiale",
    "benvenuto",
    "accordo",
    "ingaggio",
    "tesseramento",
    "firma",
    "risoluzione",
    "rescissione",
    "prestito",
    "acquisto",
    "colpo",
    "rinnovo",
    "comunicato",
    "nuovo giocatore",
    "rafforza",
    "ceduto",
    "cessione",
    "svincolato",
    "mister",
    "allenatore",
    "esonero",
    "dimissioni",
    "panchina",
    "direttore sportivo",
    "trattativa",
    "calciomercato",
    "mercato",
    "addio",
    "saluta",
    "conferma",
    "riconferma",
    "staff",
    "società",
    "presidente",
    "ripescaggio",
]

# Parole vietate: blocca Sofascore, altri sport, risultati e TUTTE le altre regioni italiane
PAROLE_VIETATE = [
    "sofascore",
    "diretta.it",
    "flashscore",
    "risultati in diretta",
    "testa a testa",
    "formazioni -",
    "risultati e classifica",
    "risultati prima categoria",
    "risultati seconda categoria",
    "risultati terza categoria",
    "risultati promozione",
    "risultati eccellenza",
    "designazioni arbitrali",
    "giudice sportivo",
    "programma gare",
    "basket",
    "pallacanestro",
    "juvecaserta",
    "serie a2",
    "volley",
    "pallavolo",
    "pallanuoto",
    "funghi",
    "tartufi",
    "agricoltura",
    "assessorato",
    # Blocco altre regioni
    "piemonte",
    "lombardia",
    "veneto",
    "liguria",
    "emilia-romagna",
    "emilia romagna",
    "toscana",
    "umbria",
    "marche",
    "lazio",
    "abruzzo",
    "molise",
    "puglia",
    "basilicata",
    "calabria",
    "sicilia",
    "sardegna",
    "friuli",
    "trentino",
]

# Squadre campane di Serie D
SQUADRE_SERIE_D_CAMPANIA = [
    "Afragolese",
    "Gelbison",
    "Paganese",
    "Sarnese",
    "Ebolitana",
    "Gladiator",
    "Ischia",
    "Nocerina",
    "Palmese",
    "Real Forio",
    "Forio",
    "Real Normanna",
    "Normanna",
    "Real Aversa",
    "Turris",
    "Puteolana",
    "Pompei",
    "Angri",
    "Acerrana",
]

# Parole geografiche campane per blindare le categorie dilettantistiche
TERRITORIO_CAMPANIA = [
    "Campania",
    "Napoli",
    "Salerno",
    "Avellino",
    "Benevento",
    "Caserta",
    "Irpinia",
    "Sannio",
    "Cilento",
    "Vesuviano",
]

FONTI_RSS = [
    # --- 1. LE TUE DUE PAGINE FACEBOOK CAMPANE (DA RSS.APP) ---
    {
        "nome": "Facebook Campano 1 (RSS)",
        "categoria": "Social Club",
        "url": "https://rss.app/feeds/KkMkJg3f4XMHZ693.xml",
        "solo_mercato": False,
    },
    {
        "nome": "Facebook Campano 2 (RSS)",
        "categoria": "Social Club",
        "url": "https://rss.app/feeds/hsPHeqFJuBMaIOem.xml",
        "solo_mercato": False,
    },
    # --- 2. PORTALI SOLO CALCIO CAMPANO ---
    {
        "nome": "SportCampania",
        "categoria": "Dilettanti",
        "url": "https://www.sportcampania.it/feed/",
        "solo_mercato": False,
    },
    {
        "nome": "Tutto Calcio Campano",
        "categoria": "Dilettanti",
        "url": "https://www.tuttocalciocampano.it/feed/",
        "solo_mercato": False,
    },
    {
        "nome": "Campania Soccer",
        "categoria": "Dilettanti",
        "url": "https://www.campaniasoccer.com/feed/",
        "solo_mercato": False,
    },
    {
        "nome": "Campania Sport",
        "categoria": "Dilettanti",
        "url": "https://www.campaniasport.it/feed/",
        "solo_mercato": False,
    },
    {
        "nome": "Campania Football",
        "categoria": "Dilettanti",
        "url": "https://www.campaniafootball.com/feed/",
        "solo_mercato": False,
    },
    {
        "nome": "Il Resto del Calcio (Campania)",
        "categoria": "Dilettanti",
        "url": "https://www.restodelcalcio.com/feed/",
        "solo_mercato": False,
    },
    # --- 3. SERIED24 SOLO SULLE SQUADRE CAMPANE ---
    {
        "nome": "SerieD24 (Campania)",
        "categoria": "Serie D",
        "url": (
            "https://news.google.com/rss/search?q=site:seried24.com+intitle:(Afragolese+OR+Gelbison+OR+Paganese+OR+Sarnese+OR+Ebolitana+OR+Gladiator+OR+Ischia+OR+Nocerina+OR+Palmese+OR+Forio+OR+Normanna+OR+Turris+OR+Puteolana+OR+Pompei+OR+Angri)+when:1d&hl=it&gl=IT&ceid=IT:it"
        ),
        "solo_mercato": True,
        "filtro_titolo": SQUADRE_SERIE_D_CAMPANIA,
    },
    # --- 4. PROFESSIONISTI CAMPANI (SERIE A, B, C) ---
    {
        "nome": "Professionisti Campania (A/B/C)",
        "categoria": "Professionisti",
        "url": (
            "https://news.google.com/rss/search?q=intitle:(Napoli+OR+Salernitana+OR+Benevento+OR+Avellino+OR+%22Juve+Stabia%22+OR+Casertana+OR+Cavese+OR+Sorrento+OR+Giugliano+OR+Savoia+OR+Scafatese)+AND+(ufficiale+OR+calciomercato+OR+acquisto+OR+firma+OR+risoluzione+OR+esonero+OR+comunicato)+-sofascore+when:1d&hl=it&gl=IT&ceid=IT:it"
        ),
        "solo_mercato": True,
    },
    # --- 5. DILETTANTI CAMPANI BLINDATI SUL TERRITORIO ---
    {
        "nome": "Eccellenza Campania",
        "categoria": "Eccellenza",
        "url": (
            "https://news.google.com/rss/search?q=intitle:(%22Eccellenza%22+AND+(Campania+OR+Napoli+OR+Salerno+OR+Avellino+OR+Benevento+OR+Caserta))+AND+(calcio+OR+calciomercato+OR+ufficiale+OR+acquisto+OR+colpo+OR+mister+OR+esonero+OR+comunicato)+when:1d&hl=it&gl=IT&ceid=IT:it"
        ),
        "solo_mercato": True,
        "filtro_titolo": TERRITORIO_CAMPANIA,
    },
    {
        "nome": "Promozione Campania",
        "categoria": "Promozione",
        "url": (
            "https://news.google.com/rss/search?q=intitle:(%22Promozione%22+AND+(Campania+OR+Napoli+OR+Salerno+OR+Avellino+OR+Benevento+OR+Caserta))+AND+(calcio+OR+calciomercato+OR+ufficiale+OR+acquisto+OR+colpo+OR+mister+OR+esonero+OR+comunicato)+when:1d&hl=it&gl=IT&ceid=IT:it"
        ),
        "solo_mercato": True,
        "filtro_titolo": TERRITORIO_CAMPANIA,
    },
    {
        "nome": "1ª, 2ª e 3ª Categoria Campania",
        "categoria": "1ª-2ª-3ª Cat.",
        "url": (
            "https://news.google.com/rss/search?q=intitle:((%22Prima+Categoria%22+OR+%22Seconda+Categoria%22+OR+%22Terza+Categoria%22)+AND+(Campania+OR+Napoli+OR+Salerno+OR+Avellino+OR+Benevento+OR+Caserta))+AND+(calcio+OR+calciomercato+OR+ufficiale+OR+acquisto+OR+colpo+OR+mister+OR+esonero+OR+comunicato)+when:1d&hl=it&gl=IT&ceid=IT:it"
        ),
        "solo_mercato": True,
        "filtro_titolo": TERRITORIO_CAMPANIA,
    },
    {
        "nome": "TuttoNapoli",
        "categoria": "Napoli",
        "url": "https://news.google.com/rss/search?q=site:tuttonapoli.net+when:1d&hl=it&gl=IT&ceid=IT:it",
        "solo_mercato": False,
    },
]

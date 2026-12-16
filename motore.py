import calendar
from datetime import datetime
import html
import re
import sqlite3
import time
import config
import feedparser
import requests

DB_PATH = "notizie.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS notizie (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            link TEXT UNIQUE,
            titolo TEXT,
            fonte TEXT,
            categoria TEXT,
            riassunto TEXT,
            data_trovata TEXT,
            mercato INTEGER
        )
    """)
    conn.commit()
    c.execute("SELECT COUNT(*) FROM notizie")
    vuoto = c.fetchone()[0] == 0
    conn.close()
    return vuoto


def pulisci_testo(testo):
    senza_tag = re.sub(r"<[^>]+>", " ", testo or "")
    return re.sub(r"\s+", " ", senza_tag).strip()


def contiene_keyword(testo):
    testo_lower = testo.lower()
    return [
        kw for kw in config.PAROLE_CHIAVE_MERCATO if kw.lower() in testo_lower
    ]


def contiene_parole_vietate(testo):
    testo_lower = testo.lower()
    vietate = getattr(config, "PAROLE_VIETATE", [])
    return any(v.lower() in testo_lower for v in vietate)


def e_notizia_recente(entry):
    ore_max = getattr(config, "ORE_MASSIME_NOTIZIA", 12)
    data_struct = entry.get("published_parsed") or entry.get("updated_parsed")
    if not data_struct:
        return True
    timestamp_articolo = calendar.timegm(data_struct)
    secondi_passati = time.time() - timestamp_articolo
    return secondi_passati <= (ore_max * 3600)


def data_leggibile(entry):
    data_struct = entry.get("published_parsed") or entry.get("updated_parsed")
    if data_struct:
        ts = calendar.timegm(data_struct)
        return datetime.fromtimestamp(ts).strftime("%d/%m/%Y %H:%M")
    return datetime.now().strftime("%d/%m/%Y %H:%M")


def invia_telegram(titolo, fonte, categoria, link, keywords, orario_pub):
    tag_mercato = (
        f"🔥 <b>MERCATO / NEWS ({', '.join(keywords[:3]).upper()})</b>"
        if keywords
        else "📢 <b>NUOVA NEWS</b>"
    )
    messaggio = (
        f"{tag_mercato}\n"
        f"🏟 <b>Fonte:</b> {html.escape(fonte)} [{html.escape(categoria)}]\n"
        f"🕒 <b>Pubblicato:</b> {html.escape(orario_pub)}\n\n"
        f"📰 {html.escape(titolo)}\n\n"
        f'🔗 <a href="{html.escape(link)}">Apri post / comunicato</a>'
    )
    url = f"https://api.telegram.org/bot{config.TOKEN}/sendMessage"
    dati = {
        "chat_id": config.CHAT_ID,
        "text": messaggio,
        "parse_mode": "HTML",
        "disable_web_page_preview": False,
    }
    try:
        r = requests.post(url, data=dati, timeout=10)
        if not r.ok:
            print("Errore Telegram:", r.text)
    except Exception as e:
        print("Errore connessione Telegram:", e)


def scansiona(primo_avvio=False):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    nuove_trovate = 0

    for fonte in config.FONTI_RSS:
        try:
            feed = feedparser.parse(fonte["url"])
            for entry in feed.entries[:15]:
                if not e_notizia_recente(entry):
                    continue

                link = entry.get("link", "").strip()
                titolo = pulisci_testo(entry.get("title", "Senza titolo"))
                riassunto = pulisci_testo(entry.get("summary", ""))[:280]

                if not link:
                    continue

                if contiene_parole_vietate(f"{titolo} {riassunto} {link}"):
                    continue

                filtro_titolo = fonte.get("filtro_titolo")
                if filtro_titolo:
                    titolo_lower = titolo.lower()
                    if not any(
                        sq.lower() in titolo_lower for sq in filtro_titolo
                    ):
                        continue

                keywords = contiene_keyword(f"{titolo} {riassunto}")
                is_mercato = 1 if keywords else 0

                if fonte["solo_mercato"] and is_mercato == 0:
                    continue

                c.execute("SELECT id FROM notizie WHERE link = ?", (link,))
                if c.fetchone():
                    continue

                orario_pub = data_leggibile(entry)

                c.execute(
                    """
                    INSERT INTO notizie (link, titolo, fonte, categoria, riassunto, data_trovata, mercato)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                    (
                        link,
                        titolo,
                        fonte["nome"],
                        fonte["categoria"],
                        riassunto,
                        orario_pub,
                        is_mercato,
                    ),
                )
                conn.commit()
                nuove_trovate += 1

                if not primo_avvio:
                    print(f"[ALERT {orario_pub}] {fonte['nome']}: {titolo}")
                    invia_telegram(
                        titolo,
                        fonte["nome"],
                        fonte["categoria"],
                        link,
                        keywords,
                        orario_pub,
                    )
        except Exception as e:
            print(f"Errore lettura feed {fonte['nome']}: {e}")

    conn.close()
    return nuove_trovate


if __name__ == "__main__":
    print("=== SCANSIONE FUTBOL CAMPANO (CLOUD 24/7) ===")
    primo_avvio = init_db()
    if primo_avvio:
        n = scansiona(primo_avvio=True)
        print(f"Database creato con {n} notizie di base.")
        requests.post(
            f"https://api.telegram.org/bot{config.TOKEN}/sendMessage",
            data={
                "chat_id": config.CHAT_ID,
                "text": (
                    "✅ <b>Radar Futbol Campano attivo 24/7 su GitHub!</b>\nDa"
                    " questo momento ogni novità arriverà anche a PC spento."
                ),
                "parse_mode": "HTML",
            },
            timeout=10,
        )
    else:
        n = scansiona(primo_avvio=False)
        print(f"Scansione completata. Nuove notizie inviate: {n}")

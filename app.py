"""Eskrima Videotheek | Streamlit + officiële YouTube Data API v3."""
import os
from html import escape
from urllib.parse import urlencode

import requests
import streamlit as st

st.set_page_config(page_title="Eskrima Videotheek | Stok & Mes", page_icon="🥋", layout="wide")

EXCLUDE = ("kallicenter", "kalli center", "kali center")
PRESETS = {
    "Stok": "eskrima stick fighting training",
    "Mes": "eskrima knife training demonstration",
    "Stok & mes": "eskrima espada y daga stick knife training",
    "Frans Stroeven": "Frans Stroeven eskrima",
}
LINKS = [
    ("SCS International", "Officiële website en uitleg over het Stroeven Combat System", "https://scseskrima.com/nl/"),
    ("Over Frans Stroeven", "Achtergrond en zijn systemen", "https://scseskrima.com/en/about-frans-and-leonora-stroeven/"),
    ("Training", "Informatie over trainingen en veelgestelde vragen", "https://scseskrima.com/nl/training/"),
    ("Seminars", "Informatie over seminars en trainingskampen", "https://scseskrima.com/nl/seminar/"),
    ("YouTube: Frans Stroeven", "Kanaal met demonstraties en eerder werk", "https://www.youtube.com/@DP19/videos"),
    ("YouTube: SCS", "Kanaal van Stroeven Combat System", "https://www.youtube.com/channel/UCYKb5ZwaCaW02KptY9ScDMA"),
    ("Eskrima.nl", "Algemene uitleg over de Filipijnse vechtkunst", "https://eskrima.nl/wat-is-eskrima/"),
]
FEATURED = [
    ("Stok: Deadly Art of Eskrima", "b1ybLoVAJOI"),
    ("Mes: Deadly Art of Eskrima", "ZQ6-4K27QR0"),
    ("Frans Stroeven Eskrima", "OvJvPfqWlYk"),
]

st.markdown("""<style>
.stApp {background:linear-gradient(150deg,#0b1423 0%,#131c2c 58%,#10182a 100%);color:#f1f5fb}
[data-testid="stHeader"] {background:transparent}
.block-container {padding-top:2rem;max-width:1230px}
h1,h2,h3,p,label {color:#f1f5fb!important}
.hero {border:1px solid #33435b;background:linear-gradient(120deg,#202c42,#101d31);border-radius:22px;padding:2rem;margin-bottom:1.4rem}
.kicker {color:#f9bd6a;font-weight:700;letter-spacing:.15em;font-size:.82rem}
.hero h1 {font-size:clamp(2rem,4vw,3.4rem);line-height:1.12;margin:.5rem 0}
.sub {color:#bfcbda!important;max-width:750px}
.pill {display:inline-block;background:#493524;color:#ffd49b;padding:.35rem .7rem;border-radius:20px;margin:.2rem;font-size:.82rem}
.info {padding:1rem 1.2rem;border:1px solid #37465b;border-radius:14px;background:#1b293b;margin-bottom:1rem}
.card {border:1px solid #33435b;border-radius:14px;padding:1rem;background:#1a2639;margin:.5rem 0 1rem}
.card a {color:#99cef9!important}
.small {color:#bbc7d6!important;font-size:.88rem}
[data-testid="stForm"] {border:1px solid #34455c;border-radius:16px}
.stButton button, [data-testid="stFormSubmitButton"] button {background:#f4b963!important;color:#192333!important;border-radius:10px;border:none;font-weight:700}
</style>""", unsafe_allow_html=True)

st.markdown("""<div class='hero'><div class='kicker'>FILIPIJNSE VECHTKUNST · VIDEOOVERZICHT</div>
<h1>ESKRIMA <span style='color:#f4b963'>VIDEOTHEEK</span></h1>
<p class='sub'>Ontdek video's over eskrima met stok, mes en espada y daga. Doorzoek YouTube en verken de achtergrond van Frans Stroeven.</p>
<span class='pill'>🥢 Stok</span><span class='pill'>🔪 Trainingsmes</span><span class='pill'>🥋 Frans Stroeven</span>
</div>""", unsafe_allow_html=True)


def get_key():
    key = os.environ.get("YOUTUBE_API_KEY", "")
    if key:
        return key
    try:
        return st.secrets.get("YOUTUBE_API_KEY", "")
    except (FileNotFoundError, KeyError, AttributeError):
        return ""


@st.cache_data(ttl=900, show_spinner=False)
def fetch_videos(query: str, api_key: str, order: str, limit: int):
    """Maximaal twee pagina's ophalen; nooit uitgesloten video's tonen."""
    all_items = []
    page_token = None
    for _ in range(2):
        params = {
            "part": "snippet", "type": "video", "q": query,
            "maxResults": 50, "order": order, "safeSearch": "moderate",
            "key": api_key, "relevanceLanguage": "nl",
        }
        if page_token:
            params["pageToken"] = page_token
        response = requests.get("https://www.googleapis.com/youtube/v3/search", params=params, timeout=15)
        try:
            payload = response.json()
        except ValueError:
            raise RuntimeError("YouTube gaf geen geldig antwoord.") from None
        if not response.ok:
            detail = payload.get("error", {}).get("message", "Onbekende API-fout")
            raise RuntimeError(f"YouTube API: {detail}")
        for result in payload.get("items", []):
            snippet = result.get("snippet", {})
            video_id = result.get("id", {}).get("videoId")
            haystack = " ".join((snippet.get("channelTitle", ""), snippet.get("title", ""), snippet.get("description", ""))).casefold()
            if video_id and not any(word in haystack for word in EXCLUDE):
                all_items.append({
                    "id": video_id,
                    "title": snippet.get("title", "Video"),
                    "channel": snippet.get("channelTitle", "Onbekend kanaal"),
                    "date": snippet.get("publishedAt", "")[:10],
                    "description": snippet.get("description", ""),
                    "thumb": snippet.get("thumbnails", {}).get("medium", {}).get("url", ""),
                })
                if len(all_items) >= limit:
                    return all_items
        page_token = payload.get("nextPageToken")
        if not page_token:
            break
    return all_items


tab_videos, tab_frans, tab_over = st.tabs(["🔎 Video's zoeken", "👤 Frans Stroeven", "ℹ️ Over deze site"])
with tab_videos:
    st.markdown("### Zoek op YouTube")
    with st.form("search"):
        c1, c2 = st.columns([1, 2])
        with c1:
            category = st.selectbox("Onderwerp", list(PRESETS))
        with c2:
            keyword = st.text_input("Extra zoekwoorden (optioneel)", placeholder="bijv. demonstratie, beginners, solo baston")
        c3, c4 = st.columns(2)
        with c3:
            choice = st.selectbox("Sorteren op", ["Relevantie", "Nieuwste", "Meest bekeken"])
        with c4:
            count = st.slider("Aantal resultaten", min_value=6, max_value=36, value=12, step=6)
        clicked = st.form_submit_button("🔎 Zoek video's", use_container_width=True)
    st.caption("Filter actief: video's van of over Kallicenter worden uitgesloten op basis van kanaalnaam, titel en beschrijving.")
    if clicked:
        key = get_key()
        if not key:
            st.warning("Voeg eerst YOUTUBE_API_KEY toe aan de Streamlit Secrets om live te zoeken. Hieronder staan alvast enkele voorbeeldvideo's.")
        else:
            query = PRESETS[category] + (" " + keyword.strip() if keyword.strip() else "")
            order = {"Relevantie": "relevance", "Nieuwste": "date", "Meest bekeken": "viewCount"}[choice]
            try:
                with st.spinner("YouTube doorzoeken..."):
                    st.session_state["videos"] = fetch_videos(query, key, order, count)
                    st.session_state["label"] = query
            except (requests.RequestException, RuntimeError) as exc:
                st.error(f"Zoeken is niet gelukt: {exc}")
    if "videos" in st.session_state:
        videos = st.session_state["videos"]
        st.markdown(f"### Resultaten voor: {st.session_state.get('label', '')}")
        if not videos:
            st.info("Geen passende video's gevonden. Probeer andere zoekwoorden.")
        for i in range(0, len(videos), 3):
            for col, video in zip(st.columns(3), videos[i:i+3]):
                with col:
                    if video["thumb"]:
                        st.image(video["thumb"], use_container_width=True)
                    st.markdown(f"**{escape(video['title'])}**")
                    st.caption(f"{video['channel']} · {video['date']}")
                    st.link_button("▶ Bekijk op YouTube", f"https://www.youtube.com/watch?v={video['id']}", use_container_width=True)
    else:
        st.markdown("### Uitgelicht van Frans Stroeven")
        for col, (title, vid) in zip(st.columns(3), FEATURED):
            with col:
                st.image(f"https://img.youtube.com/vi/{vid}/hqdefault.jpg", use_container_width=True)
                st.markdown(f"**{title}**")
                st.link_button("▶ Bekijk op YouTube", f"https://www.youtube.com/watch?v={vid}", use_container_width=True)
        st.caption("Dit zijn vaste videolinks, geen live zoekresultaten.")

with tab_frans:
    st.markdown("## Frans Stroeven & SCS")
    st.markdown("""<div class='info'>Frans Stroeven is oprichter van het Stroeven Combat System (SCS),
    een benadering van eskrima en zelfverdediging. Op de SCS-site vind je informatie over
    eskrima, pangamot, trainingen en seminars.</div>""", unsafe_allow_html=True)
    for title, desc, url in LINKS:
        st.markdown(f"<div class='card'><strong>{escape(title)}</strong><br><span class='small'>{escape(desc)}</span><br><a href='{escape(url, quote=True)}' target='_blank' rel='noopener noreferrer'>Open website ↗</a></div>", unsafe_allow_html=True)

with tab_over:
    st.markdown("## Over de videotheek")
    st.write("Deze onafhankelijke bezoekerswebsite toont YouTube-zoekresultaten met de officiële YouTube Data API. De zoekresultaten worden niet door de site gehost.")
    st.write("De Kallicenter-filter werkt op de metadata die YouTube verstrekt. Een video kan alsnog door de filter glippen wanneer de herkomst niet herkenbaar is aan kanaalnaam, titel of beschrijving. Voor volledig uitsluiten moet je ook het exacte YouTube-kanaal-ID invullen in een uitgebreidere kanaalfilter.")
    st.info("Train met veilig oefenmateriaal en onder deskundige begeleiding. Deze website is niet verbonden aan Frans Stroeven, SCS of YouTube.")
    st.caption("Bronnen: scseskrima.com · eskrima.nl · YouTube-kanalen en de Google YouTube Data API-documentatie.")

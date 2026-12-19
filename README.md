# Eskrima Videotheek

Een Nederlandstalige Streamlit-website om op YouTube filmpjes over eskrima met stok en mes te zoeken, met een filter tegen Kallicenter en links naar Frans Stroeven.

## Starten op je eigen computer
1. Installeer Python 3.10 of nieuwer.
2. Open een terminal in de map en voer uit: `pip install -r requirements.txt`
3. Maak een YouTube Data API v3-sleutel via [Google Cloud Console](https://console.cloud.google.com/) (project maken, API activeren, API-sleutel maken).
4. Stel de sleutel in via je omgevingsvariabele `YOUTUBE_API_KEY`, of maak `.streamlit/secrets.toml` met:

   ```toml
   YOUTUBE_API_KEY = "JOUW_API_SLEUTEL"
   ```

5. Start: `streamlit run app.py`.

## Op GitHub zetten en publiceren
1. Maak op GitHub een nieuwe repository, bijvoorbeeld `eskrima-videotheek`.
2. Upload `app.py`, `requirements.txt`, `.gitignore` en `README.md`.
3. Ga naar [share.streamlit.io](https://share.streamlit.io/), meld aan met GitHub, maak een nieuwe app en kies `app.py`.
4. Ga bij het publiceren naar **Advanced settings > Secrets** en voeg toe:

   ```toml
   YOUTUBE_API_KEY = "JOUW_API_SLEUTEL"
   ```

5. Publiceer de app. **Deel de API-sleutel nooit via GitHub.**

De site toont standaard drie vaste links naar Frans Stroeven-video's; voor zoeken is de API-sleutel verplicht.

## Filter
De filter sluit resultaten uit wanneer `kallicenter`, `kalli center` of `kali center` in de titel, beschrijving of kanaalnaam staat. Onherkenbaar vermelde uploads kunnen niet volledig uitgesloten worden; voeg indien bekend het officiële kanaal-ID toe voor sterkere uitsluiting.

## Bronnen
- https://scseskrima.com/nl/
- https://scseskrima.com/en/about-frans-and-leonora-stroeven/
- https://scseskrima.com/nl/training/
- https://scseskrima.com/nl/seminar/
- https://www.youtube.com/@DP19/videos
- https://www.youtube.com/channel/UCYKb5ZwaCaW02KptY9ScDMA
- https://eskrima.nl/wat-is-eskrima/
- https://developers.google.com/youtube/data/reference/rest/v3/search/list

Onafhankelijke website, niet gelieerd aan partijen hierboven.

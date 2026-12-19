# Eskrima Videotheek (GitHub Pages)

Deze versie gebruikt **HTML, CSS en JavaScript**, geen Python, server of API-sleutel.

## Publiceren via GitHub Pages
1. Maak een nieuwe **public** repository op GitHub, bijvoorbeeld `eskrima-videotheek`.
2. Upload `index.html` en `README.md` naar de **hoofdmap** van de repository.
3. Ga naar **Settings > Pages**.
4. Kies bij **Build and deployment**: **Deploy from a branch**.
5. Selecteer **main** en **/(root)** en klik **Save**.
6. Open de URL die GitHub Pages bij Settings > Pages toont, gewoonlijk `https://GEBRUIKERSNAAM.github.io/eskrima-videotheek/`.

## Wat doet de website?
- Filtert in een bestaande, geselecteerde videolijst op categorie en zoekwoord.
- Sluit Kallicenter uit de eigen lijst uit op basis van de opgenomen metadata.
- De knop **Zoek meer op YouTube** zoekt op YouTube met `-kallicenter`. Deze externe uitsluiting is niet waterdicht.
- Toont links naar Frans Stroeven, SCS, trainingen, seminars en eskrima.nl.

## Hoe voeg je zelf video's toe?
Open `index.html` in GitHub en zoek het JavaScript-gedeelte `const videos = [` onderaan. Voeg daar objecten toe met `title`, `id`, `cat` en `author`.

## Waarom geen live zoekresultaten in de pagina?
GitHub Pages host statische websites. Een live YouTube API-integratie is mogelijk, maar een geheim API-token in publiek zichtbare JavaScript zetten is onveilig. Daarom gebruikt deze versie een vaste videolijst en een link naar YouTube voor bredere zoekacties.

## Bronnen
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- https://scseskrima.com/nl/
- https://scseskrima.com/en/about-frans-and-leonora-stroeven/
- https://www.youtube.com/@DP19/videos
- https://eskrima.nl/wat-is-eskrima/

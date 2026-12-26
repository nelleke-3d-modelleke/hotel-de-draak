# Hotel De Draak – FreeCAD-model

<a href="https://nelleke-3d-modelleke.github.io/hotel-de-draak/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/hotel-de-draak/)**

![hotel-de-draak](renders/geheel.png)

Grand Hotel De Draak, Grote Markt 36-38 in Bergen op Zoom: twee huizen naast het stadhuis. Links St. Joris met balkon en vlaggen, rechts De Draak met de vergulde draak op het portiek. Een herberg De Draak staat al in 1406 in de stadsarchieven. De witte gevels zijn 19e-eeuws. Rijksmonument 9130. Het model toont de buitenkant zoals die er rond 2010 uitzag, voor de brand van 2013: zonder terras en zonneschermen, met de letters HOTEL DE DRAAK (nu staat er GRAND HOTEL DE DRAAK). Het interieur zit er niet in.

- `model/Hotel_De_Draak.FCStd` – mm, x = oost, y = noord, z = 0 = NAP +9,10 m (stoep voor het hotel), oorsprong = hart van de BAG-omtrek.
- `scripts/`: `bouw.sh`, `inkleuren.py`, `renders.sh`.

## Bronnen
Omschrijving in het Rijksmonumentenregister, foto's van de Rijksdienst voor het Cultureel Erfgoed (Ger Barbiers, 2001), van Parsifal2000 en Michiel1972 (2010) en van Michielverbeek (2023) op Wikimedia Commons, laserhoogte, luchtfoto's en gebouwenregister. De volledige lijst met makers, licenties en ophaaldatum staat in [`referentie/RECHTEN.md`](referentie/RECHTEN.md).

## Maten
- Voorgevels: twee foto's samen teruggerekend, gemiddeld 5 pixels verschil. Dat is enkele centimeters; delen die ver uitsteken zijn minder zeker.
- Omtrek: gebouwenregister (BAG). Daken en nok: laserhoogte (AHN), ongeveer 0,2 m.

## Aangenomen
- De vensters in de zijgevel aan de steeg en in de westgevel. De witte achtergevel staat deels op een foto uit 2001.
- Dakkapellen, dakramen en schoorstenen aan zij- en achterkant volgen de luchtfoto's van 2025 en 2026, dus van na de herbouw.
- Het achterhuis en de verbindingsgang zijn vereenvoudigd.
- De diepte van het portiek, de deuren daarin en de profielen van de lijsten.
- De draak is vrij geboetseerd naar foto's van de voorkant; de rug is niet te zien. De vlaggen en bordjes zijn vereenvoudigd.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI). Foto's van anderen zijn niet opgenomen.

## Bijwerken
Het oude stadhuis ernaast is een grijs blok met de hoofdvormen uit [ons eigen model](https://nelleke-3d-modelleke.github.io/oude-stadhuis/), inclusief de poort boven de St. Annastraat. Dat blok maak je met `scripts/stadhuis_blok.py`, na `buurt.py`.

Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/hotel-de-draak/) bij. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling). Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.

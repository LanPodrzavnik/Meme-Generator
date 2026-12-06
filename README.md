Meme Generator

Opis projekta
Meme Generator je spletna aplikacija, izdelana v programskem jeziku Python. Uporabniku omogoča nalaganje lastne slike, dodajanje zgornjega in spodnjega besedila ter ustvarjanje mema.

Funkcionalnosti
- Nalaganje slike preko spletnega obrazca.
- Vnos zgornjega in spodnjega besedila.
- Generiranje nove slike z dodanim besedilom.
- Prikaz ustvarjenega mema v brskalniku.
- Shranjevanje naloženih in ustvarjenih slik.

Zagon aplikacije z Dockerjem
Za uporabo aplikacije mora biti nameščen Docker Desktop.

1. Gradnja Docker slike
docker build -t meme-generator 
2. Zagon aplikacije
docker run --name meme-generator -p 5000:5000 meme-generator
3. Dostop do aplikacije
Aplikacija je dostopna v spletnem brskalniku na naslovu:
http://localhost:5000
4. Zagon preko Docker Compose
Aplikacijo lahko zaženemo tudi z ukazom:
docker compose up --build

Obdelava slike
1. Uporabnik preko spletnega obrazca naloži sliko in vnese zgornje ter spodnje besedilo.
2. Flask prejme datoteko in besedilo.
3. Pillow odpre sliko in nanjo nariše besedilo.
4. Generirana slika se shrani v mapo static/generated.
5. Ustvarjeni meme se prikaže v brskalniku.

3. Pillow odpre sliko in nanjo nariše besedilo.
4. Generirana slika se shrani v mapo `static/generated`.
5. Ustvarjeni meme se prikaže v brskalniku.

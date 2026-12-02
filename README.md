# M&T Apartment · Turda

Site de prezentare pentru M&T Apartment, apartament în regim hotelier în centrul Turzii.

**Online:** https://mtapartment.ro/

## Structura

- `index.html` – tot site-ul (texte RO/EN, stiluri, scripturi). Caută ✏️ în fișier pentru locurile de modificat.
- `en.html` – versiunea în engleză, **generată automat** din `index.html` de `build-en.py`. Nu o modifica direct.
- `fonturi/` – fonturile Newsreader și Manrope, găzduite pe site (mai rapid și fără Google Fonts, bine pentru GDPR).
- `referinte.html` – autorii și licențele pozelor cu Turda (nu o șterge).
- `404.html` – pagina pentru adrese greșite.
- `imagini/` – pozele apartamentului (`.webp`) în 3 mărimi: `nume.webp` (mare), `nume-800.webp`, `nume-480.webp`.
  Telefonul descarcă automat mărimea potrivită. Dacă schimbi o poză, înlocuiește toate 3 variantele.
  Tot aici: pozele cu Turda (de pe Wikimedia Commons) și `og.jpg` (poza din previzualizarea linkului).
- `icon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest` – iconițe.
- `robots.txt`, `sitemap.xml` – pentru Google.
- `_headers` – cât timp păstrează browserul pozele și fonturile (folosit de Cloudflare).

## Cum modifici

1. Editezi `index.html` (sau alte fișiere).
2. `python build-en.py` – regenerează versiunea în engleză.
3. `git add -A && git commit -m "ce ai schimbat" && git push`
4. În 1–2 minute Cloudflare publică singur varianta nouă.

## Domeniu și găzduire

- Domeniul `mtapartment.ro` e cumpărat prin Hostico; se administrează din panoul ROTLD.
- Nameserverele domeniului duc la Cloudflare (DNS gratuit).
- Site-ul e găzduit gratuit pe Cloudflare (Workers cu fișiere statice, setări în `wrangler.jsonc`), legat de acest repo: orice `git push` pe `main` îl publică.
- Regulile de cache sunt în `_headers`.

## Rulare locală

```
python -m http.server 8765
```

apoi deschide http://localhost:8765

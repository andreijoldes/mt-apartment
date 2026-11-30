# M&T Apartment · Turda

Site de prezentare pentru M&T Apartment, apartament în regim hotelier în centrul Turzii.

**Online:** https://andreijoldes.github.io/mt-apartment/

## Structura

- `index.html` – tot site-ul (texte RO/EN, stiluri, scripturi). Caută ✏️ în fișier pentru locurile de modificat.
- `referinte.html` – autorii și licențele pozelor cu Turda (nu o șterge).
- `404.html` – pagina pentru adrese greșite.
- `imagini/` – pozele apartamentului (`.webp`) și `og.jpg` (poza din previzualizarea linkului).
- `icon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest` – iconițe.
- `robots.txt`, `sitemap.xml` – pentru Google.

## Cum modifici

1. Editezi fișierele.
2. `git add -A && git commit -m "ce ai schimbat" && git push`
3. În 1–2 minute GitHub Pages publică singur varianta nouă.

## Rulare locală

```
python -m http.server 8765
```

apoi deschide http://localhost:8765

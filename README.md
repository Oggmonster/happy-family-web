# wonderlab.se

Webbsidan för Happy Family och Wonderlab Studios. Bara filer: ingen byggprocess, inget ramverk, inga kakor, ingen spårning och inget som hämtas från någon annan.

| | |
|---|---|
| `public/index.html` | Förstasidan: en dag med familjen, från morgon till natt |
| `public/press/` | Presskitet, med en zip att ladda ner |
| `public/links.js` | **Alla länkar på ett ställe.** Fyll i Steam, YouTube, TikTok, Instagram och mejl här. En tom länk visas inte |
| `public/site.css`, `public/site.js` | Utseendet, och familjen som går med när man läser |
| `public/_headers` | Säkerhet och hur länge webbläsaren sparar filer |
| `tools/art.py` | Ritar sidans bilder med spelets egna figurer: `python tools/art.py <spelets mapp> [<mapp med nya skärmbilder>]` |
| `tools/clip.sh` | Gör en film ur spelet till ett tyst klipp |

## Titta på den här

```
python -m http.server 8788 --directory public
```

## Lägga ut den på Cloudflare

Sidan ligger på Cloudflare Pages (gratis). Domänen och mejlen stannar hos Websupport: bara `www` pekas om, med en enda post.

**Första gången**

1. **Sidan.** I Cloudflare: Workers & Pages > Create application > Pages > GitHub > `happy-family-web`. Projektnamnet blir adressen, till exempel `happyfamilygame` ger `happyfamilygame.pages.dev`. Lämna **Build command** tomt och skriv `public` som **Build output directory**. Save and Deploy. Nu syns sidan.
2. **Domänen hos Cloudflare.** I projektet: Custom domains > Set up a custom domain > `www.wonderlab.se`. Gör det här **före** steg 3, annars blir det fel 522.
3. **Domänen hos Websupport.** I DNS-inställningarna: ta bort A-posten för `www` (den pekar på 37.9.175.180, Websupports egen sida) och lägg till en CNAME från `www` till `<projektnamn>.pages.dev`. Rör inte MX-posterna eller posterna för `mail` och `mail2`, det är mejlen.
4. **Utan www.** `wonderlab.se` går inte att peka hit utan att flytta namnservrarna. Finns det en omdirigering (redirect) hos Websupport: skicka den till `https://www.wonderlab.se`. Annars: skriv alltid ut adressen med www.

Därefter läggs varje push till `main` ut av sig själv.

## När Steam-sidan finns

Skriv adressen i `public/links.js`. Då byts "The Steam page is being packed." mot en knapp på alla sidor.

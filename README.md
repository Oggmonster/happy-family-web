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

Sidan ligger på https://happy-family.wonderlab-studios.workers.dev som en Worker (gratis). Inställningarna står i `wrangler.jsonc`. `worker/clips.js` skickar klippen i delar, för annars spelar iPhone dem inte.

**Första gången:** Compute > Workers & Pages > Create application > from Git repository > `happy-family-web`. Skriv `happy-family` som **Project name** (samma namn som i `wrangler.jsonc`), lämna **Build command** tomt och låt **Deploy command** stå kvar som `npx wrangler deploy`. Deploy. Därefter läggs varje push till `main` ut av sig själv.

**Egen adress:** en Worker kan bara få `www.wonderlab.se` om domänens namnservrar flyttas till Cloudflare. Gör man det måste mejlposterna hos Websupport (MX, `mail`, `mail2` och eventuella TXT-poster) finnas hos Cloudflare **innan** namnservrarna byts, annars slutar mejlen komma fram.

**Byts projektets namn** i Cloudflare ska det bytas i `wrangler.jsonc` också, och GitHub kopplas om under Settings > Build. Annars läggs inget nytt ut. Står det "disconnected from your Git account": ge appen Cloudflare Workers and Pages tillgång till projektet på https://github.com/settings/installations.

**Byts adressen** ska den bytas i `public/index.html`, `public/press/index.html`, `public/robots.txt` och `public/sitemap.xml` (delningsbild och sökmotorer).

**Provköra här:** `npx wrangler dev`.

## När Steam-sidan finns

Skriv adressen i `public/links.js`. Då byts "Coming to Steam. We are still packing." mot en knapp på alla sidor.

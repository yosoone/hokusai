# Hokusai 北斎

A guide to Katsushika Hokusai and the Great Wave by Yoso, tattoo artist in Miyazaki: his life, the Great Wave, the Manga, his place in the history of Japanese tattoo, free public-domain images, and a shop of books, prints and wear with Amazon affiliate links.

Live at <https://hokusai.yoso.one>. Plain HTML and CSS, published with GitHub Pages. No build tool: edit the pages directly.

## Pages

| Page | File |
| --- | --- |
| Home | `index.html` |
| The Great Wave | `great-wave/index.html` |
| Thirty-six Views of Mount Fuji | `thirty-six-views/index.html` |
| Life and names | `life/index.html` |
| Manga | `manga/index.html` |
| Hokusai and the tattoo | `tattoo/index.html` |
| The Water Margin (Suikoden) | `suikoden/index.html`, written by `suikoden/build.py` |
| Free images | `free-images/index.html` |
| Shop | `shop/index.html` |

Styles are in `assets/style.css`. Each folder holds one `index.html`, so addresses stay clean (`/great-wave/`).

## Images

The Hokusai images are kept in `images/met/`, each at 1600 and 800 pixels (`met-<Met object number>-1600.jpg` and `-800.jpg`). They are public domain under The Metropolitan Museum of Art's Open Access programme (CC0) and were downloaded on 1 December 2026. `images/met/manifest.json` lists every file with its title, date, accession number, credit line and Met page. Each picture on the site links to its page at the Met.

### The Water Margin (Suikoden)

`suikoden/index.html` is written by `suikoden/build.py`: edit the `SECTIONS` list there (one entry per picture: the Met file name such as `a_27`, the Japanese caption cut into the block, its English, the story and the alt text), then run `python3 suikoden/build.py`. The pictures come from the Met's copy of *Shinpen suiko gaden* (2013.715a–d, CC0). They are kept in `images/met/` as `suikoden-<opening>-1600.jpg` and `-800.jpg` (for example `suikoden-a27-800.jpg`), made from the Met's 4000 px scans downloaded on 2 December 2026, and listed in `manifest.json`. To add a picture, save its 1600 and 800 px copies there under the same names, then add it to `SECTIONS`.

### Adding your own waves

On `tattoo/index.html`, add your pictures under 'The wave on the skin', for example:

```html
<figure><img src="../images/wave-01.jpg" alt="Wave tattoo by Yoso, back piece, 2026"><figcaption>Back piece, 2026.</figcaption></figure>
```

Put the photo in `images/`. Every image needs alt text naming the work and the medium.

## Affiliate links

Amazon links carry the tag `yosotattoostu-20`, open in a new tab, are marked `rel="sponsored"` and show a small (ad) label. Every footer carries the Amazon Associates statement. Books link to a single edition (`/dp/ISBN`); prints and wear link to an Amazon search, which keeps working when listings change.

To add a link, copy an existing `<a class="buy" …>…</a><span class="ad">(ad)</span>` and change the address. Keep the (ad) label: Amazon requires a label beside every paid link.

## Search engines

Every page has its own title, description, canonical address and structured data (JSON-LD) in the `<head>`. `sitemap.xml` lists the pages; add any new page there. `robots.txt` lets search engines in and keeps AI training crawlers out.

## Top of the page

This site shows a small round crop of the Great Wave's crest at the top (`.wave-mark` in `assets/style.css`) instead of the family mark, by Yoso's choice. It links to this site's home; the footer's 'Yoso' still links to the hub.

## Mailing list

This site has no sign-up form (Yoso's choice). `HAS_LIST = False` at the top of `check.py` turns that check off.

## Publishing an update (beta number)

The footer of every page shows the beta number. To publish, in this folder:

```
python3 release.py "What changed"
```

It moves the number in `VERSION` up by one, writes it into every footer, runs `check.py` (and puts everything back if the check fails), then commits and pushes. Run `python3 check.py` on its own any time.

## Undo

```
git revert HEAD
git push
```

© 2026 Yoso

#!/usr/bin/env python3
"""Writes suikoden/index.html from the SPREADS list below. Run: python3 suikoden/build.py

Each spread is a page opening from the Met's copy of Shinpen suiko gaden (2013.715a–d).
'id' is the Met's file name (volume letter a–d, then the opening number).
Images live in images/met/ as suikoden-<id>-1600.jpg and -800.jpg, made from the Met's
4000 px scans (public domain, CC0), downloaded 2 December 2026.
"""
from pathlib import Path

VERSION = (Path(__file__).resolve().parent.parent / "VERSION").read_text().strip()

def MET_FILE(spread_id, w):
    return f"suikoden-{spread_id.replace('_', '')}-{w}.jpg"   # in images/met/, from the Met's 4000 px scans

BOOK = "<i>Shinpen suiko gaden</i>"
CREDIT = "The Metropolitan Museum of Art, 2013.715a–d, public domain"

# (section heading, intro paragraphs, [spreads])
SECTIONS = [
    ("Shi Jin, the Nine Dragons", "shi-jin", [
        "Shi Jin is the son of a village headman. He spends his father's money on teachers of arms, and his father "
        "has him tattooed by a master craftsman: nine dragons over his shoulders, arms and chest. The whole county "
        "calls him 'Nine Dragons'.<sup><a href=\"#n3\">3</a></sup> He is the first of the novel's tattooed heroes, "
        "and in Hokusai's pictures the dragons are drawn on his skin.",
    ], [
        ("a_27", "九紋龍史進王進と較量す",
         "Nine Dragons Shi Jin tests his skill against Wang Jin.",
         "Wang Jin, a fencing master in flight from the capital, stays at the Shi farm and sees the young man "
         "training. Shi Jin challenges him and is thrown with a single stroke of the staff. On the left page he "
         "falls, and the dragons show on his arm and shoulder; on the right his father looks on. Shi Jin then "
         "asks Wang Jin to teach him.",
         "Shi Jin, with dragon tattoos on his arm and shoulder, knocked to the ground by Wang Jin's staff, "
         "while his father watches"),
        ("a_31", "李吉獵戸少華山の光景を説",
         "The hunter Li Ji tells of Mount Shaohua.",
         "Midsummer, after his father's death. Shi Jin sits on a bench under the willows to cool off, fan in hand, "
         "his robe open on a tattooed shoulder. The hunter Li Ji comes by and tells him about the bandits who "
         "have settled on Mount Shaohua nearby.<sup><a href=\"#n3\">3</a></sup>",
         "Shi Jin seated on a bench in the shade with a fan, a dragon tattoo on his bare shoulder, and the hunter "
         "Li Ji pointing towards a mountain"),
        ("a_33", "九紋龍荘戸を會合して賊を防ん事を圖る",
         "Nine Dragons gathers the farm households to plan the defence against the bandits.",
         "Shi Jin calls the families of his estate together and they agree to stand against the bandits if they "
         "come down the mountain.",
         "Villagers crowding into the Shi farm under willow trees"),
        ("a_37", "九紋龍勇を奮て跳澗虎を擒捉",
         "Nine Dragons, full of courage, captures Tiger Leaping the Gorge.",
         "The bandit Chen Da, called 'Tiger Leaping the Gorge', rides down to force a way through the village. "
         "Shi Jin meets him in the field, seizes him and takes him prisoner.",
         "Battle on horseback: Shi Jin seizing the bandit Chen Da among fighting men"),
        ("a_44", "九紋龍荘前に縣尉と戰ふ",
         "Nine Dragons fights the county constable in front of the farm.",
         "Shi Jin makes friends with the bandit chiefs, and when the county comes to arrest him he fights his way "
         "out, burns his own farm and leaves the village.",
         "Night battle in front of a burning farm, with a rider and soldiers"),
    ]),
    ("Lu Da and the butcher", "lu-da", [
        "On the road Shi Jin meets Lu Da, a garrison major in the town of Weizhou, a huge man with a short temper "
        "and a strong sense of justice.<sup><a href=\"#n4\">4</a></sup>",
    ], [
        ("a_46", "史進魯達に伴はれて路に李忠に逢ふ",
         "Shi Jin, with Lu Da, meets Li Zhong on the road.",
         "In Weizhou Shi Jin and Lu Da come across Li Zhong, a street performer selling plasters and showing off "
         "with the staff. He turns out to be Shi Jin's first teacher.<sup><a href=\"#n4\">4</a></sup>",
         "Shi Jin and the bearded Lu Da beside a bridge, with a crowd watching a street performer"),
        ("a_52", "經畧府の提轄鄭屠を拳殺す",
         "The major of the commissioner's office kills the butcher Zheng with his fists.",
         "Lu Da hears that the butcher Zheng, who calls himself 'Lord of the West', has cheated a singer and her "
         "old father. He goes to the butcher's shop and, meaning only to give him a beating, kills him with "
         "three punches. He has to run.<sup><a href=\"#n4\">4</a></sup>",
         "Lu Da striking the butcher Zheng in his shop, with meat hanging from the beams"),
    ]),
    ("The Flowery Monk on Mount Wutai", "lu-zhishen", [
        "To escape arrest Lu Da becomes a monk at the monastery on Mount Wutai and takes the name Lu Zhishen. "
        "Monastery life does not suit him. The novel calls him the 'Flowery Monk' (<span class=\"ja\">花和尚</span>) "
        "for the tattoo on his back, which it shows when he strips off his robe, drunk:"
        "<sup><a href=\"#n5\">5</a></sup>",
    ], [
        ("a_64", "魯智深［?］一桶の酒を喫ふ",
         "Lu Zhishen drinks a whole bucket of wine.",
         "A man carries buckets of wine up the mountain. He will not sell to monks, so Lu Zhishen takes a bucket "
         "and drinks it dry. The empty buckets lie on the left page.<sup><a href=\"#n5\">5</a></sup>",
         "The monk Lu Zhishen, drunk, by a pine tree, with the wine seller and his buckets"),
        ("a_66", "魯智深大に醉て衆人を亂打す",
         "Lu Zhishen, very drunk, lays into the crowd.",
         "Back at the gate the monks try to stop him, and he beats his way through them with a staff.",
         "Lu Zhishen, bare to the waist, swinging a staff above fallen monks at the monastery gate"),
    ]),
]

QUOTES = {
    "shi-jin": ("又請高手匠人與他刺了這身花繡，肩臂胸膛總有九條龍，滿縣人口順，都叫他做『九紋龍』史進。",
                "He also had a master craftsman tattoo his whole body: on his shoulders, arms and chest there are "
                "nine dragons in all, and everyone in the county calls him 'Nine Dragons' Shi Jin.",
                "<i>Shuihu zhuan</i>, chapter 2", "n3"),
    "lu-zhishen": ("智深把皂直裰褪膊下來，把兩隻袖子纏在腰裏，露出脊背上花繡來，搧著兩個膀子上山來。",
                   "Zhishen pulled his black robe down off his arms, tied the two sleeves round his waist, showing "
                   "the tattoo on his back, and came up the mountain flapping his arms.",
                   "<i>Shuihu zhuan</i>, chapter 4", "n5"),
}


def figure(spread_id, cap_ja, cap_en, story, alt):
    url = "../images/met/" + MET_FILE(spread_id, 800)
    full = "../images/met/" + MET_FILE(spread_id, 1600)
    vol = spread_id[0]
    volname = {"a": "1", "b": "2", "c": "3", "d": "4"}[vol]
    return (
        f'<figure id="{spread_id}"><a class="zoom" href="{full}"><img src="{url}" width="800" height="534" '
        f'alt="{alt}. Opening from Shinpen suiko gaden, woodblock-printed book illustrated by Katsushika Hokusai" '
        f'loading="lazy" decoding="async"></a>'
        f'<figcaption><span class="cap-ja" lang="ja">{cap_ja}</span> · {cap_en} '
        f'Katsushika Hokusai, {BOOK}, book {volname}, opening {spread_id}. {CREDIT}.</figcaption></figure>\n'
        f'<p>{story}</p>\n'
    )


def quote(key):
    zh, en, where, note = QUOTES[key]
    return (f'<blockquote class="source"><p class="ja" lang="zh-Hant">{zh}</p>'
            f'<p class="small">{en} ({where}.<sup><a href="#{note}">{note[1:]}</a></sup> '
            f'English: draft translation.)</p></blockquote>\n')


body = []
for title, key, intro, spreads in SECTIONS:
    body.append(f'<h2 id="{key}">{title}</h2>\n')
    for p in intro:
        body.append(f'<p>{p}</p>\n')
    if key in QUOTES:
        body.append(quote(key))
    for s in spreads:
        body.append(figure(*s))

LEAD = "https://hokusai.yoso.one/images/met/" + MET_FILE("a_27", 800)
DESC = ("Hokusai's pictures for the Water Margin (Shinpen suiko gaden): the tattooed heroes Shi Jin and "
        "Lu Zhishen, scene by scene, with the stories behind them.")

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hokusai's Water Margin: the Tattooed Heroes</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://hokusai.yoso.one/suikoden/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Hokusai 北斎 · Yoso">
<meta property="og:title" content="Hokusai's Water Margin: the Tattooed Heroes">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="https://hokusai.yoso.one/suikoden/">
<meta property="og:image" content="{LEAD}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#163e6c">
<link rel="icon" href="../images/yoso-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;500;700&family=Zen+Kaku+Gothic+New:wght@400;500&family=IBM+Plex+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="../assets/style.css">
<script type="application/ld+json">{{"@context": "https://schema.org", "@type": "Article", "headline": "Hokusai's Water Margin: the tattooed heroes", "description": "{DESC}", "author": {{"@type": "Person", "@id": "https://hub.yoso.one/#yoso", "name": "Yoso", "url": "https://hub.yoso.one"}}, "about": {{"@type": "Book", "name": "Shinpen suiko gaden", "alternateName": "新編水滸画伝", "illustrator": {{"@type": "Person", "name": "Katsushika Hokusai", "alternateName": "葛飾北斎"}}, "url": "https://www.metmuseum.org/art/collection/search/78636"}}, "image": "{LEAD}", "url": "https://hokusai.yoso.one/suikoden/", "inLanguage": "en", "isPartOf": {{"@type": "WebSite", "name": "Hokusai 北斎", "url": "https://hokusai.yoso.one/"}}}}</script>
</head>
<body>
<a class="wave-mark" href="../" aria-label="Hokusai home"></a>
<header class="masthead">
  <a class="name" href="../">Hokusai<span>北斎</span></a>
  <nav class="sections" aria-label="Sections"><a href="../great-wave/">The Great Wave</a><a href="../thirty-six-views/">36 Views of Fuji</a><a href="../life/">Life</a><a href="../manga/">Manga</a><a href="../tattoo/">Tattoo</a><a href="../suikoden/" aria-current="page">Suikoden</a><a href="../free-images/">Free images</a><a href="../shop/">Shop</a></nav>
</header>
<main>
<p class="label">Suikoden · 水滸伝</p>
<h1>The Water Margin: the tattooed heroes</h1>
<p class="lede"><span class="ja">新編水滸画伝</span> · Hokusai's pictures, scene by scene</p>
<p>From 1805 Hokusai illustrated <i>Shinpen suiko gaden</i>, a new illustrated edition of the Chinese novel <i>The Water Margin</i> (<i>Suikoden</i>, <span class="ja">水滸伝</span>) with text by Kyokutei Bakin. The Metropolitan Museum of Art holds a set of four of its woodblock-printed books, photographed page by page and free to use.<sup><a href="#n1">1</a></sup> Illustrating long novels like this was Hokusai's main work until about 1815.<sup><a href="#n2">2</a></sup></p>
<p>This page follows the first two of the novel's tattooed heroes through Hokusai's pictures. Each picture carries a short caption cut into the block; it is given here in Japanese and in English, with the story around it. The pictures read from right to left, like the book.</p>
{''.join(body)}
<h2>Hokusai and the tattoo</h2>
<p>Hokusai draws Shi Jin's dragons on his skin each time he is stripped to fight or rest. Lu Zhishen's back, which the novel calls tattooed, stays plain in these two scenes. Twenty years later Utagawa Kuniyoshi's prints of the same heroes gave tattoos to many more of them, and those prints fed the tattoo culture of Edo: see <a href="../tattoo/">Hokusai and the Japanese tattoo</a>.</p>
<p class="small">More scenes from the set will be added. The whole book can be read at <a href="https://www.metmuseum.org/art/collection/search/78636">the Met</a>.</p>
<section class="notes" aria-label="Notes"><p class="label">Notes</p><ol>
<li id="n1">Katsushika Hokusai, <a href="https://www.metmuseum.org/art/collection/search/78636"><i>An Illustrated New Edition of Suikoden (The Water Margin) (Shinpen suiko gaden)</i></a>, 1805–38, set of four woodblock-printed books, ink on paper, The Metropolitan Museum of Art, 2013.715a–d, Purchase, Mary and James G. Wallach Foundation Gift, 2013. Openings are named by the Met's image files (book a–d, then the opening).</li>
<li id="n2">'<a href="https://pulverer.si.edu/node/180">Hokusai as an Illustrator of Books</a>', <i>The World of the Japanese Illustrated Book: The Gerhard Pulverer Collection</i>, Freer Gallery of Art and Arthur M. Sackler Gallery, Smithsonian Institution.</li>
<li id="n3">Shi Nai'an, <i>Shuihu zhuan</i> (<span class="ja">水滸傳</span>), 120-chapter edition (late Ming), chapter 2, 'Wang jiaotou si zou Yan'an fu, Jiuwenlong da nao Shijia cun'. Chinese text from the <a href="https://zh.wikisource.org/zh-hant/%E6%B0%B4%E6%BB%B8%E5%82%B3_(120%E5%9B%9E%E6%9C%AC)/%E7%AC%AC002%E5%9B%9E">Wikisource transcription</a>.</li>
<li id="n4">Ibid., chapter 3, 'Shi dalang ye zou Huayin xian, Lu tixia quan da Zhenguanxi'. <a href="https://zh.wikisource.org/zh-hant/%E6%B0%B4%E6%BB%B8%E5%82%B3_(120%E5%9B%9E%E6%9C%AC)/%E7%AC%AC003%E5%9B%9E">Wikisource transcription</a>.</li>
<li id="n5">Ibid., chapter 4, 'Zhao yuanwai chong xiu Wenshu yuan, Lu Zhishen da nao Wutai shan'. <a href="https://zh.wikisource.org/zh-hant/%E6%B0%B4%E6%BB%B8%E5%82%B3_(120%E5%9B%9E%E6%9C%AC)/%E7%AC%AC004%E5%9B%9E">Wikisource transcription</a>.</li>
</ol></section>
</main>
<footer class="site">
  <p>Images: The Metropolitan Museum of Art, public domain (CC0), unless stated. English translations of captions and quotations are drafts.</p>
  <p>&copy; 2026 <a class="hub-link" href="https://hub.yoso.one">Yoso</a> · <span class="version" data-version>Beta {VERSION}</span></p>
</footer>
<script src="../assets/viewer.js" defer></script>
</body>
</html>
"""

Path(__file__).with_name("index.html").write_text(page, encoding="utf-8")
print("wrote suikoden/index.html")

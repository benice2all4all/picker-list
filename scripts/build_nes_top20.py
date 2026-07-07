import requests, re, json
from pathlib import Path

repo = Path(__file__).resolve().parents[1]
outdoc = repo / 'docs/category-guides/nes-top-20-most-valuable.md'
assetdir = repo / 'assets/images/nes-top-20'
assetdir.mkdir(parents=True, exist_ok=True)
ENTRY_COUNT = 200
CHECKED_DATE = '2026-07-07'

url = 'https://www.pricecharting.com/console/nes?sort=highest-price'

rows = []
cursor = None
while len(rows) < ENTRY_COUNT:
    page_url = f'{url}&format=json'
    if cursor:
        page_url += f'&cursor={cursor}'
    r = requests.get(page_url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=30)
    r.raise_for_status()
    data = r.json()
    products = data.get('products', [])
    if not products:
        break
    for product in products:
        title = product.get('productName', '').strip()
        product_uri = product.get('productUri', '').strip()
        href = f'https://www.pricecharting.com/game/nes/{product_uri}' if product_uri else ''
        loose = product.get('price1', '')
        new = product.get('price2', '')
        cib = product.get('price3', '')
        imgsrc = product.get('imageUri', '')
        if imgsrc:
            imgsrc = imgsrc.replace('/60.jpg', '/240.jpg')
        rows.append(dict(title=title, href=href, loose=loose, cib=cib, new=new, img=imgsrc))
        if len(rows) >= ENTRY_COUNT:
            break
    next_cursor = data.get('cursor')
    if not next_cursor or next_cursor == cursor:
        break
    cursor = next_cursor
rows = rows[:ENTRY_COUNT]

def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

for item in rows:
    slug = slugify(item['title'])
    fp = assetdir / f'{slug}.jpg'
    item['local_img'] = f'../../assets/images/nes-top-20/{slug}.jpg'
    if item['img'] and (not fp.exists() or fp.stat().st_size < 1000):
        ir = requests.get(item['img'], headers={'User-Agent': 'Mozilla/5.0'}, timeout=30)
        if ir.status_code == 200 and ir.content:
            fp.write_bytes(ir.content)

notes = {
    'Family Fun Fitness Stadium Events': ('Holy-grail Bandai athletic-pad game. Look for the blue Bandai Family Fun Fitness branding, not the common World Class Track Meet. Box/manual multiply value.', 'Extremely faked/reproed. Verify label, board, screws, and provenance before paying real money.'),
    'Nintendo World Championship Gold': ('Gold competition cartridge from Nintendo Power contest. Usually bare gold cart with plain label; not a normal retail release.', 'Counterfeits are everywhere. Treat as fake until opened/verified by an expert.'),
    'Mega Man [5 Screw]': ('Early 5-screw variant of Mega Man. Normal Mega Man is valuable too, but the 5-screw cartridge shell is the premium variant.', 'Confirm it is actually 5-screw and not a cart swap. Check back shell screws and board/date codes.'),
    'Zelda Test Cartridge': ('Nintendo service/test cartridge, usually yellow/gold-style Zelda-themed diagnostic cart. Rare service-center item, not retail.', 'Huge fake risk. Verify PCB and service-cart details; do not buy off label alone.'),
    'NES Test Station': ('Nintendo service hardware used by repair centers. Not a game, but it shows up in NES value lists and is a major target if found in a shop/garage.', 'Bulky; needs completeness/testing. Missing cables/modules hurt badly.'),
    'Nintendo M82': ('Store demo kiosk/display unit that holds multiple NES games. Big-ticket retail display piece.', 'Hardware/display item, not a cart. Condition, working status, and controllers matter.'),
    'Little Samson': ('Late-release Taito action platformer. One of the best realistic retail-game targets because it can show up as a normal loose cart.', 'Common repro label/cart target. Check label quality, board, and sold comps.'),
    'Bubble Bath Babes': ('Unlicensed Panesian adult puzzle game. Plain black cart style; very scarce and expensive.', 'Adult/unlicensed title. Lots of repros; authenticate board and shell.'),
    'Cheetahmen II': ('Unlicensed Active Enterprises oddball. Often associated with Action 52. Valuable because of scarcity/infamy.', 'Repros exist; condition and box matter a lot.'),
    'Hot Slots': ('Unlicensed Panesian adult casino game. One of the big three adult NES titles.', 'Authenticate carefully; do not rely on label alone.'),
    'Peek-a-Boo Poker': ('Unlicensed Panesian adult card/poker game. Another major adult-title target.', 'High repro risk. Board verification strongly recommended.'),
    'Flintstones Surprise at Dinosaur Peak': ('Late-release Taito retail game. One of the most important normal-looking NES carts to recognize.', 'Do not confuse with the cheaper Flintstones Rescue of Dino & Hoppy.'),
    'Analogue NT Mini Noir': ('Modern premium FPGA NES-compatible console, not an original NES game. Valuable if boxed/complete.', 'Include only as hardware target; not a vintage cart.'),
    'Power Pad Test Cartridge': ('Nintendo service/test cartridge for Power Pad diagnostics. Rare service-center item.', 'Verify PCB. Test carts are easy to fake with printed labels.'),
    'Myriad 6-in-1': ('Unlicensed multicart. Myriad version is much rarer than Caltron 6-in-1.', 'Confirm Myriad label/version; Caltron is valuable but different.'),
    'Power Blade 2': ('Late-release Taito action game. Realistic high-value retail cart target.', 'Check condition; box/manual are very expensive.'),
    'Joystick Test Cartridge': ('Nintendo service/test diagnostic cartridge for controllers/joystick testing.', 'Authenticate PCB and label; likely not something casual sellers recognize.'),
    'Panic Restaurant': ('Late-release Taito platformer. Valuable, colorful label; realistic estate/garage sale target.', 'Repros exist. Confirm board and avoid paying up for damaged labels.'),
    'Control Deck Test Cartridge': ('Nintendo service diagnostic cart for control deck testing.', 'Service cart; expert authentication needed before serious money.'),
    'Port Test Cartridge': ('Nintendo service diagnostic cartridge for port testing.', 'Service cart; label-only identification is not enough.'),
}

lines = []
lines.append(f'# Top {ENTRY_COUNT} Most Valuable NES Games & Cartridges')
lines.append('')
lines.append('Printable picker guide for spotting high-value NES targets at estate sales, garage sales, flea markets, thrift stores, and game lots.')
lines.append('')
lines.append(f'**Value source:** PriceCharting NES highest loose-price list, checked **{CHECKED_DATE}**. Values move; verify sold comps before paying up.')
lines.append('')
lines.append('**Important:** this list includes oddball Nintendo service/test cartridges and a few hardware/display entries because they appear in NES value lists. For field picking, the most realistic normal retail-game targets here are **Little Samson**, **Flintstones: Surprise at Dinosaur Peak**, **Power Blade 2**, **Panic Restaurant**, and **Mega Man 5-screw**.')
lines.append('')
lines.append('## Fast rules')
lines.append('')
lines.append('- **Loose** = cartridge/item only.')
lines.append('- **CIB** = complete in box; box/manual can multiply value.')
lines.append('- **New** = sealed; extremely condition-sensitive and authentication-sensitive.')
lines.append('- Anything over **$500** has fake/repro risk. Open the cart and verify the board before paying real money.')
lines.append('- Do not pay PriceCharting full value at a sale unless you can authenticate and inspect condition.')
lines.append('- For resale, try to buy at **30–50% of realistic sold value**, less if untested or questionable.')
lines.append('')
lines.append('## Quick visual table')
lines.append('')
lines.append('| Rank | Image | Title | Loose | CIB | New/Sealed | Picker note |')
lines.append('|---:|---|---|---:|---:|---:|---|')
for i, item in enumerate(rows, 1):
    note = notes.get(item['title'], ('High-value NES target. Confirm exact title/variant, authenticity, label condition, and sold comps before paying up.', 'Authenticate before paying serious money; high-value NES carts are common repro targets.'))[0]
    lines.append(f"| {i} | <img src=\"{item['local_img']}\" width=\"80\"> | [{item['title']}]({item['href']}) | {item['loose'] or '—'} | {item['cib'] or '—'} | {item['new'] or '—'} | {note} |")
lines.append('')
lines.append('## Field entries')
lines.append('')
for i, item in enumerate(rows, 1):
    note, warning = notes.get(item['title'], ('High-value NES target. Confirm exact title/variant, authenticity, label condition, and sold comps before paying up.', 'Authenticate before paying serious money; high-value NES carts are common repro targets.'))
    lines.append(f"### {i}. {item['title']}")
    lines.append('')
    lines.append(f"<img src=\"{item['local_img']}\" width=\"180\">")
    lines.append('')
    lines.append(f"- **Loose:** {item['loose'] or '—'}")
    lines.append(f"- **CIB:** {item['cib'] or '—'}")
    lines.append(f"- **New/sealed:** {item['new'] or '—'}")
    lines.append(f"- **What to look for:** {note}")
    lines.append(f"- **Caution:** {warning}")
    lines.append(f"- **Value page:** {item['href']}")
    lines.append('')
lines.append('## NES authentication checklist')
lines.append('')
lines.append('- Check cartridge front/back label quality and wear consistency.')
lines.append('- Check screw count: 5-screw variants matter on some early games.')
lines.append('- Open high-value carts with a 3.8mm security bit and compare PCB to verified boards.')
lines.append('- Look for EPROMs, modern boards, new solder, wrong mask ROMs, wrong board code, or printed repro labels.')
lines.append('- For boxes, inspect flap wear, gloss, print dots, cardboard age, inserts, and manual registration cards.')
lines.append('- For sealed games, authentication is mandatory; shrinkwrap can be faked.')
lines.append('- Use eBay sold, PriceCharting, and specialist groups before paying serious money.')
lines.append('')
lines.append('## Best realistic garage-sale targets')
lines.append('')
lines.append('These are the ones most likely to hide in a normal NES box without the seller realizing:')
lines.append('')
for t in ['Little Samson', 'Flintstones Surprise at Dinosaur Peak', 'Power Blade 2', 'Panic Restaurant', 'Mega Man [5 Screw]', 'Myriad 6-in-1']:
    it = next((x for x in rows if x['title'] == t), None)
    if it:
        lines.append(f"- **{it['title']}** — loose around **{it['loose']}**")
lines.append('')
lines.append('## Skip/pause before buying')
lines.append('')
lines.append('- Any “rare NES” cart with a perfect new-looking label and no provenance.')
lines.append('- Any high-value cart the seller will not let you inspect closely.')
lines.append('- Any cartridge priced from graded/sealed comps when it is loose/raw.')
lines.append('- Any “Nintendo World Championship” cart unless expert-authenticated.')
lines.append('')

outdoc.parent.mkdir(parents=True, exist_ok=True)
outdoc.write_text('\n'.join(lines) + '\n', encoding='utf-8')
(repo / 'data').mkdir(exist_ok=True)
(repo / f'data/nes-top-{ENTRY_COUNT}-pricecharting-{CHECKED_DATE}.json').write_text(json.dumps(rows, indent=2), encoding='utf-8')
print(outdoc)
print('rows', len(rows), 'images', len(list(assetdir.glob('*.jpg'))))

<p align="center"><img src="assets/hero.png" alt="GIT-FED red mascot with headphones holding a gold coin" width="420"></p>
<p align="center"><img src="assets/icon.png" alt="GIT-FED mascot icon" width="96"></p>

# GIT-FED Mascot

Every GIT-FED mascot, in one place. One hard coded HTML website, no backend,
no build step. Small copies of all 149 mascot images live inside
`index.html`; each card links to the full file in Google Drive.

**Live site**

- Git-FED: https://git-fed.github.io/git-fed-mascot/
- MuseAiBot: https://museaibot.github.io/git-fed-mascot/
- Full files: [mascots folder in Google Drive](https://drive.google.com/drive/folders/1TT2J9imCQPFecKe9IO22N7eMXZAhXSDr)

## The sets

| Set | Images |
| --- | ---: |
| Main Mascot | 21 |
| Red Mascot Themes | 12 |
| Tech Poses | 41 |
| More Poses | 30 |
| Christmas | 10 |
| New Year | 20 |
| Pirate | 15 |
| **Total** | **149** |

Plus 4 ZIP packs and the prompts file in the Downloads section of the site.
The full 154-file Drive catalog is in [`data/catalog.json`](data/catalog.json),
and the original prompts and design notes are in
[`data/mascot_prompts_and_details.md`](data/mascot_prompts_and_details.md).

## The mascot

A coral-red, rounded 2D character with oversized cream eyes, a wide toothy
grin, pale-blue headphones, and a bold dark-navy outline. He appears alone,
on transparent backgrounds in the full Drive files, in poses that change
while the identity stays the same.

## Run it

Open `index.html` in any browser. That is all. Search and set filters are
hard coded in the page; nothing calls a server.

## Check it

```sh
python3 scripts/check_site.py
```

Verifies 149 mascot cards, the favicon links, and the catalog count.

## Rights

Site code is MIT licensed (see `LICENSE`). The mascot artwork itself is
Git-FED's character and is not covered by the MIT license.

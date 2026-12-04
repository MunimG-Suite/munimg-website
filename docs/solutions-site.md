# MunimG Solutions website

Since 03-12-2026 the website opens on the firm, MunimG Solutions, not on one
product. The home page lists five products. Four of them have a page in the
same look. Vikri keeps its own page and look (see `regional-site.md`).

The owner approved every page from a mockup first: the home page design, the
MunimG ERP page design, and then the words of each page, one page at a time,
between 25-11-2026 and 03-12-2026. The owner asked for a look that is clean,
uncluttered, premium and user friendly.

## Pages

| Address | Page | File |
| --- | --- | --- |
| `/` | MunimG Solutions home page, with the five products | `index.html` |
| `/erp/` | MunimG ERP, with the Windows and Android downloads | `erp/index.html` |
| `/danta/` | Danta, coming soon | `danta/index.html` |
| `/seva-diary/` | Seva Diary, coming soon | `seva-diary/index.html` |
| `/ud/` | UD (Uttar Dayitva), coming soon | `ud/index.html` |
| `/vikri/` | Vikri, unchanged | `vikri/index.html` |

Before this change `/` was the MunimG ERP download page. The downloads now
live at `/erp/`. MunimG ERP is the first row on the home page and is the only
product marked `Available`.

The Astrology and Driving School pages, the Vikri pages, the old `/regional/`
addresses and the download redirects in `_redirects` are unchanged. They are
not listed on the home page.

## Words

The owner chose the words. Do not change a headline, a selling line or a list
line without asking the owner. What the owner asked for:

- Plain, direct words that say what the app does and what the customer gets.
- Short lines such as `No more writing manually.` and `Remind and recover fees.`
- No clever lines that need a second reading.
- The home page headline is `Powerful apps. Easy to use.` The word "simple"
  was rejected for the apps.
- No "About" section and no postal address.
- The products must be visible on the first screen.

Each product page has the same parts: the name, a three-line selling line, one
plain sentence, the main button, a list of five or six lines, and the contact
band.

### Lines to confirm against the apps

These lines were written from project notes and source, not from a test of the
released apps. Confirm them before a release that depends on them.

- MunimG ERP (Windows 1.4.4, Android 1.2.1): profit can be seen at any time;
  GST reports open in about one click; salary is worked out from attendance;
  the app shows whom you have to pay as well as who owes you.
- Danta: `Android and Windows`. The Danta store notes also say the name needs
  a name and trademark check.
- UD: `It is completely encrypted.` Everything a person writes, and every
  photo and voice note, is encrypted on the phone. A few labels the app needs
  to work (the chapter, who it is shared with, the dates) are not.
- Seva Diary: the page leaves out voter-list import and paid bulk messages on
  purpose.

`Tell me when it is ready` is a promise. Someone must message those people
when each app is released.

## Look and files

- One shared stylesheet: `assets/site.css`. Every page links it with a version,
  for example `/assets/site.css?v=2c954a781d9a`. The version is the first 12
  characters of the SHA-256 sum of the file. After any change to the file,
  update the version in all five pages. A test checks it. Without this, a
  returning visitor can keep seeing the old look.
- Icons: `assets/icons/` (`erp.png`, `vikri.png`, `danta.png`,
  `seva-diary.png`, `ud.png`).
- Fonts: Newsreader for headings and Inter for text, loaded from Google Fonts.
- Colours: navy `#13235a`, gold `#a8750f` for the G in the name, bright gold
  `#f0b84a` for the WhatsApp button.
- The pages are plain HTML. They use no script, form or cookie.
- Layout: two columns from 960 px wide; one column below that; phone rules at
  560 px and below. All links are at least 44 px tall.
- The UD list has longer row names, so its section has the extra class
  `wide-names`.

## Downloads

Only `/erp/` has download links. They point at the release files on GitHub:

- Windows: `MunimG.ERP-1.4.4.msi` (shown as `Version 1.4.4 · 64-bit`)
- Android: `MunimG.ERP-1.2.1.apk` (shown as `Version 1.2.1 · APK file`)

For a new ERP release, change the two links and the two version lines in
`erp/index.html`, and the `DOWNLOADS` list in `tests/test_solutions_site.py`.

The pages for Danta, Seva Diary and UD have no download link. They show
`Coming soon` and one WhatsApp button. Add a real link only when a release is
approved. No APK, installer or store address is invented.

## Contact

Every page shows `+91 92 25 25 25 66`, one telephone link and at least one
WhatsApp link to the same number. Each WhatsApp link opens a ready message that
names the product.

## Publishing

`scripts/build_public_site.mjs` copies the public files into `public/`. The
folders `assets`, `erp`, `danta`, `seva-diary` and `ud` were added to its
list. A new page folder is not published until it is added there. A test
checks the list.

## Checks

From the website checkout, run:

```powershell
python -m unittest discover -s tests -v
```

`tests/test_solutions_site.py` covers the stylesheet version, one heading and
one main area per page, each page's own canonical address, local links and
files, the contact number, the order of the five products, downloads only on
the ERP page, no script or form, and the build script's folder list.

Before pushing, also run `git diff --check` and look at each page at wide and
narrow widths. Keep test output and temporary files in the task folder on D:.

### Check record - 03-12-2026

The pages were checked from a publish-like copy on D:, made with the build
script's own file list and opened through a small local web server.

- Each of the five pages was measured at 320, 390, 800, 960 and 1366 px
  against its approved mockup: the page height and every row position were
  the same in all 25 cases. No page ran off the side, no link was under 44 px
  tall, every picture loaded, and both fonts loaded.
- Pictures of each page at 390, 800 and 1366 px were compared with the mockup
  pixel by pixel: no pixel differed in all 15 pairs.
- The checks in `tests/test_solutions_site.py` were repeated by a PowerShell
  script on the same files: all passed.
- Through the local server, `/`, `/erp/`, `/danta/`, `/seva-diary/`, `/ud/`,
  `/vikri/` and `/vikri/support/` answered 200. A home page row opened the ERP
  page, `All products` went back, and the Vikri row opened the Vikri page.
- The owner looked at the built pages through the same local server on
  03-12-2026 and said they look right. This approves the look. It is not
  permission to publish.

Not run: the Python tests, the Node build script, `git diff --check` and the
knowledge-base refresh. Python, Node and Git were not available in the
assistant's shell. The owner runs them. Not checked: a real phone, the hosted
site, a real download, a real WhatsApp message.

## ERP referrals

The old `/join` web address is retired. In the current ERP apps, an owner
uses **Copy referral code** in Plan and access. The invited owner can paste
the code when creating their first company.

## Known open points

- `404.html` carries the Vikri name and sends people to Vikri support, also
  for wrong addresses on the firm pages. Frequency 2/10, severity 2/10,
  score 4. Left unchanged.
- A visitor who wants the ERP download now needs one more click from the home
  page.
- The firm pages have no browser tab icon (favicon).

## Rollback

Revert the commit that made this change. That restores the old `index.html`,
removes the folders `assets`, `erp`, `danta`, `seva-diary` and `ud`, and
restores the build script's folder list. The change touches no app data,
account records, release files or Vikri pages.

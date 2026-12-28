# MunimG Solutions website

Since 03-12-2026 the website opens on the firm, MunimG Solutions, not on one
product. The home page lists five products. Four of them have a page in the
same look. Vikri keeps its own page and look (see `regional-site.md`).

The owner approved every page from a mockup first: the home page design, the
MunimG ERP page design, and then the words of each page, one page at a time,
between 25-11-2026 and 03-12-2026. The owner asked for a look that is clean,
uncluttered, premium and user friendly.

On 04-12-2026 the owner approved a new look from a mockup: the photo look.
Each page now has a photo on its first screen, a gold line under the
headline, a white card for its list with a coloured icon on each row, and a
navy wave above the contact band. The owner said "Yes, I like it". This
approves the look. It is not permission to publish. The plain look of
03-12-2026 was never published.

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
live at `/erp/`. The home page lists Danta, Vikri, MunimG ERP, Seva Diary and UD in that
order. Vikri and MunimG ERP are marked `Available`. The two Vikri buttons open public download routes. Each route redirects to the installer in the published notice for that platform. A customer can download without signing in.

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

Each product page has the same parts: the app icon and name, a three-line
selling line, a gold line, one plain sentence, where the app will run (only
for apps that are coming soon), the main button, a list of five or six lines
with an icon each, and the contact band.

### Words changed with the photo look

The approved photo-look mockup changed these words. All other words are the
same as on the pages of 03-12-2026.

- Danta: the plain sentence is now `Your whole dental clinic in one app.`
  The word "dental" was added. The share text (`og:description`) has the
  same change.
- Home page: a new navy button under the headline, `Talk to us` with
  `Message us on WhatsApp`. It opens the same WhatsApp message as the
  contact band.
- Top bar: the home page shows `Products` and a navy `Contact` button. Each
  product page shows `Contact` and a navy `All products` button. The old
  `All products` link above the app name is gone.
- Danta, Seva Diary and UD: where the app will run is shown as labels, for
  example `Coming soon` above `Android`. Danta has two labels, Android and
  Windows. They replace the old line with `Coming soon` and the platforms.

### Lines to confirm against the apps

These lines were written from project notes and source, not from a test of the
released apps. Confirm them before a release that depends on them.

- MunimG ERP (Windows 1.4.4, Android 1.0.0): profit can be seen at any time;
  GST reports open in about one click; salary is worked out from attendance;
  the app shows whom you have to pay as well as who owes you.
- Danta: the labels `Android` and `Windows`. The Danta store notes also say
  the name needs a name and trademark check.
- UD: `It is completely encrypted.` Everything a person writes, and every
  photo and voice note, is encrypted on the phone. A few labels the app needs
  to work (the chapter, who it is shared with, the dates) are not.
- Seva Diary: the page leaves out voter-list import and paid bulk messages on
  purpose.

`Tell me when it is ready` is a promise. Someone must message those people
when each app is released.

## Look and files

- One shared stylesheet: `assets/site.css`. Every page links it with a version,
  for example `/assets/site.css?v=f17e06deed95`. The version is the first 12
  characters of the SHA-256 sum of the file. After any change to the file,
  update the version in all five pages. A test checks it. Without this, a
  returning visitor can keep seeing the old look. Save the file as UTF-8
  without a byte order mark (BOM) and with LF line ends. Otherwise the test
  works out a different sum.
- Icons: `assets/icons/` (`erp.png`, `vikri.png`, `danta.png`,
  `seva-diary.png`, `ud.png`).
- Photos: `assets/photos/` (see Photos below).
- Fonts: Newsreader for headings and Inter for text, loaded from Google Fonts.
  The Newsreader link asks for weights 400 to 700, because the name in the
  top bar uses weight 650.
- Colours: navy `#13235a`, gold `#a8750f` for the G in the name, bright gold
  `#f0b84a` for the WhatsApp button. The list icons are blue `#2c56c9`, green
  `#1c7a4d` or dark gold `#9a6a0a`, each on a light background.
- The pages are plain HTML. They use no script, form or cookie.

### Page structure

- Top bar (`header.bar`): the name on the left. On the right, one plain link
  and one navy button (`.pill`). On a phone only the navy button shows.
- First screen (`.stage`): a soft background with the page's photo on the
  right. The class on `<body>` picks the photo: `home`, `page-erp`,
  `page-danta`, `page-seva` or `page-ud`. The MunimG ERP page uses
  `.stage.flat`, because "How to install" comes before the wave.
- Left side: the name, the selling line, the gold line (`svg.swoosh`), the
  plain sentence, the labels for where the app will run (`ul.runs-on`; they
  are labels, not buttons) and the main button (`.dl`).
- Right side: the list in a white card (`ul.card`). Each row on a product
  page has an icon (`.ico`, blue, `.green` or `.gold`). On the home page the
  card holds the five product rows (`ul.card.list`, each row an `a.row`).
- Contact band: a navy wave with a gold line (`svg.wave`) leads into it.
- The gold line and the wave each use a colour fade with an id (`sw` and
  `wg`). Each page has each id once.
- Layout: two columns from 1024 px wide. From 1200 px a strip on the right
  stays free for the photo. From 1024 to 1199 px each list line sits under
  its name. Below 1024 px there is one column, and the photo becomes a soft
  corner at the top. Phone rules apply at 560 px and below, and very narrow
  phone rules at 380 px and below. All links are at least 44 px tall.
- The UD list has longer row names, so its section has the extra class
  `wide-names`.
- The list icons are line drawings in the style of the Feather icon set (MIT
  licence). The tooth and rupee drawings are our own.

## Photos

The four photos are saved in the site, in `assets/photos/`. The pages and
the stylesheet do not load anything from Unsplash's server.

| File | Used on | Unsplash photo id | Size |
| --- | --- | --- | --- |
| `shop.jpg` | home page and MunimG ERP | `photo-1771033834141-023d630b3965` | 234,795 bytes |
| `dental-clinic.jpg` | Danta | `photo-1629909615184-74f495363b67` | 179,677 bytes |
| `village-road.jpg` | Seva Diary | `photo-1647184223407-ef8273a6822c` | 481,456 bytes |
| `living-room.jpg` | UD | `photo-1787390629829-abb32b3025c5` | 275,184 bytes |

All four are JPEG files of 1600 x 1000 pixels. They were fetched on
04-12-2026 from `images.unsplash.com` with
`?fm=jpg&fit=crop&w=1600&h=1000&q=70`.

Licence: Unsplash's licence page (read on 04-12-2026) says its images can be
used for free, for commercial and non-commercial purposes, with no
permission needed. Each photo's own page on Unsplash was not opened. The free
licence is taken from the file address pattern: `images.unsplash.com/photo-...`,
not the paid `plus.unsplash.com/premium_photo-...`.

To change a photo, save the new photo under a new file name in
`assets/photos/` and change its line near the top of `assets/site.css`. Then
update the `?v=` version in the five pages. A new file name makes sure a
returning visitor gets the new photo. In that line, `--shift` moves the photo
sideways so its subject shows beside the list, and `--photo-o` sets how
strong it looks.

## Downloads

The home page lists Windows and Android for ERP. The ERP page offers both
downloads from MunimG-Suite/MunimG-Releases on GitHub.

- Windows 1.5.2 uses `MunimG.ERP-1.5.2.msi` from `v1.5.2`.
- Android 1.0.2 build 3 uses `MunimG-ERP-1.0.2-build3-arm64-v8a.apk` from
  `android-direct-v1.0.2-build3`. This APK requires a 64-bit Android system on an ARM64 device.
  It verifies signed update notices.
  The earlier Android downloads were withdrawn on 15 December 2026.

When a new release is approved, check its GitHub download against the verified
installer, then update `erp/index.html` and `tests/test_solutions_site.py`.
Keep the Android version and build number visible together.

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
files (also the colour fades the drawings point at), the contact number, the
order of the five products, the two links in the top bar, the ERP and Vikri download links, the `Coming soon` labels (the same platforms as on the home
page), a photo for each page, photos and pictures only from this site
(Google Fonts is the only other website a page loads from), no script or
form, no draft words, and the build script's folder list.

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

### Check record - 04-12-2026

This record is for the photo look. Each page is the approved mockup page with
the real stylesheet version. The stylesheet is the mockup stylesheet with new
comments and with the photos read from `assets/photos/`. No style rule was
changed. A copy of the files as they were before this change is kept on D:
in the task folder, in `backup-real-20261204\`.

- The words, head tags and links of each page were compared with the pages
  of 03-12-2026. The only changes are the ones under "Words changed with the
  photo look", the Newsreader weights (now 400 to 700), and the design parts
  (photo, gold line, icons, cards, wave). Every WhatsApp message, the
  telephone link and both ERP download addresses are unchanged.
- The pages were checked from a publish-like copy on D:, made with the build
  script's own file list and opened through a small local web server.
- Each of the five pages was measured at 320, 390, 800, 1024, 1200, 1366 and
  1672 px: 35 of 35 had no sideways overflow, no link under 44 px tall, no
  broken picture, and both fonts loaded. At 1366 and 390 px every page height
  is the same as in the mockup.
- Pictures at 1366 and 390 px were compared with the mockup pictures pixel by
  pixel. Outside the photo no pixel differed. Inside the photo the colours
  differ a little, because the saved JPEG files are encoded differently from
  the files Unsplash sent to the mockup.
- The local server's log shows each of the four photos answered from
  `assets/photos/` (status 200) for every page that uses it. The pages and
  the stylesheet name no unsplash.com address.
- Every local link, picture and `#` target in the five pages answered from
  the copy (69 of 69). `/vikri/` and a missing address (the 404 page) still
  load as before. No other page uses `assets/site.css`.
- The checks in `tests/test_solutions_site.py` were repeated by a PowerShell
  script on the same files: all passed.
- The owner looked at the built pages through the same local server on
  04-12-2026 and said they look right. This approves the look. It is not
  permission to publish.

Not run: the Python tests, the Node build script, `git diff --check` and the
knowledge-base refresh. Python, Node and Git were not available in the
assistant's shell. The owner runs them. Not checked: a real phone, slow
internet (each photo is 180 to 480 KB), screen readers, the hosted site.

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
- Each photo adds 180 to 480 KB to its page. How fast the photos load on a
  slow phone connection was not checked.

## Rollback

To go back from the photo look to the plain look of 03-12-2026, restore the
earlier versions of the five pages, `assets/site.css`,
`tests/test_solutions_site.py` and this file, and remove `assets/photos/`.

To remove the firm site entirely, revert the commit that made it. That
restores the old `index.html`, removes the folders `assets`, `erp`, `danta`,
`seva-diary` and `ud`, and restores the build script's folder list. The
change touches no app data, account records, release files or Vikri pages.

# World News — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205) [![rank](https://make.fun/badge/news-image-20261205/hghjb-afk/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205) [![reward](https://make.fun/badge/news-image-20261205/hghjb-afk/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

make.fun bounty entry: **"Sum up 5 December's world news in one image"**
(https://make.fun/bounty/news-image-20261205)

`main.py` (Python 3 standard library only, no network) draws the
infographic at run time and writes it to `/output/entry.png`. It uses a
hand-written 5x7 bitmap font (A-Z, 0-9 and `.,:%-'`) and a hand-written
PNG encoder (8-bit RGB, zlib level 9, no timestamps). No image data is
embedded: every pixel is computed by the program when it runs. The
image is 1024×1024 PNG. Running `main.py` twice produces byte-identical
output (verified by SHA-256).

Note: the bitmap font is ASCII only, so the image writes GONZALEZ
without an accent on the A. The name is Edmundo González.

## What the image shows

Eight stories that led world news on Saturday 5 December 2026, in a
big-stat layout: each row carries one story's key figure or word, its region
and date, and a one-line headline. Several stories happened late on
4 December and were first reported on 5 December in Asia; each item on the
image carries its own event date so nothing is misdated.

| # | Story | Event date | Sources |
|---|-------|------------|---------|
| 1 | Russian ballistic missiles hit Kyiv overnight; at least 2 killed and 17 injured, with further strikes in the early hours of 5 Dec (5 more injured). The fifth consecutive day of strikes on the capital (1 Dec mass attack, 2 Dec drone attack, 3 Dec shopping-centre strike, 4 Dec evening missiles, 5 Dec early-morning missiles). | Night of 4–5 Dec 2026 | Reuters, Al Jazeera, Kyiv Independent, Ukrinform (4–5 Dec) |
| 2 | Militants attack Barrick's Reko Diq copper-gold mine camp in Chagai, Balochistan, and take several hostages including foreign nationals; security forces launch a rescue operation; Barrick confirms the attack. Hostage numbers are unconfirmed (an official says 3–4; the group's claim of 20+ hostages and 50+ killed is unverified and is not used). | Early 5 Dec 2026 | Reuters, Geo TV, Dawn, Arab News (5 Dec) |
| 3 | A truck catches fire in the Jikeng Tunnel on the Shenhai Expressway in Fuding, Fujian, trapping 26 people. 22 died at the scene and 4 more later died in hospital — death toll updated to 26 on 5 Dec. | Night of 4–5 Dec 2026 (~23:50, 4 Dec) | Xinhua, CCTV, China Daily (5 Dec), Al Jazeera, SCMP |
| 4 | The Gambia votes in its presidential election; incumbent Adama Barrow seeks a third term against six challengers (main rivals Ousainou Darboe and Talib Bensouda). About 1.14 million registered voters; polls 08:00–17:00 GMT; the winner is decided in a single round. | 5 Dec 2026 | Al Jazeera, IEC via Daily News Egypt, CDD West Africa (4–5 Dec) |
| 5 | Venezuelan opposition leader Edmundo González, who landed back in Caracas on 3 Dec after 27 months in exile in Spain, is due at the Virgin of Coromoto pilgrimage in Guanare, alongside María Corina Machado. Wording corrected after verification: an earlier draft said "due back in Venezuela", which is wrong — he had already returned on 3 Dec; he is due at the pilgrimage, not due back in the country. | 5 Dec 2026 (return 3 Dec) | MercoPress, EFE via multiple outlets (3–4 Dec) |
| 6 | A US F-16 crashes near the Strait of Hormuz off Oman; the pilot ejects and is rescued by an unmanned surface vessel (drone boat), and is in good condition. Cause is under investigation; reports that it may have been shot down are unconfirmed and are not stated as fact. | 4 Dec 2026 | US Central Command, CNN, WSJ, Al Jazeera (4–5 Dec) |
| 7 | India's central bank (RBI) unexpectedly raises its benchmark repo rate by 50 basis points to 6.00% (from 5.50%), MPC voting 5–1, to fight inflation above its 6% tolerance limit — the steepest hike since September 2022. | 4 Dec 2026 | Economic Times, Hindu BusinessLine, Business Standard, WSJ (4 Dec) |
| 8 | Death toll in Indonesia's Papua unrest rises to at least 62 killed and 69 injured, with 11,000+ evacuated, per national police spokesman Johnny Eddizon Isir. Unrest began 1 Dec. (Reuters notes it could not independently verify the police account; the 54/2/13 breakdown describes the injured — 54 civilians, 2 military, 13 police — not the dead.) | Announced 4 Dec 2026 | Nikkei Asia / Reuters, Al Jazeera, AP, Kyodo (4 Dec) |

## Files

- `main.py` — draws `entry.png` at run time and writes it to `/output/entry.png` (stdlib only, bitmap font + hand-written PNG encoder)
- `entry.png` — the infographic, 1024×1024, 14,413 bytes
- `LICENSE` — MIT

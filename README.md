# World News — 5 December 2026

make.fun bounty entry: **"Sum up 5 December's world news in one image"**
(https://make.fun/bounty/news-image-20261205)

`main.py` (Python 3 standard library only, no network) writes the infographic
to `/output/entry.png`. The image is 1024×1024 PNG. Running `main.py` twice
produces byte-identical output (verified by SHA-256).

## What the image shows

Eight stories that led world news on Saturday 5 December 2026. Several
happened late on 4 December in the Americas and were first reported on
5 December in Asia; each item on the image carries its own event date so
nothing is misdated.

| # | Story | Event date | Sources |
|---|-------|------------|---------|
| 1 | Small plane drops leaflets over Havana calling for free elections and free speech; Cuba's President Díaz-Canel condemns a "flagrant violation" of airspace; a Cuban military jet is scrambled; the US denies involvement; nobody has claimed the flight. | 4 Dec 2026 (morning, Havana) | Reuters (4 Dec), AP, Al Jazeera (4 Dec), CNN |
| 2 | Former US national security adviser John Bolton sentenced to 6 months in prison for mishandling classified information — 1,000+ pages of diary notes shared with his wife and daughter; $2.25m fine; prosecutors had sought 5 years. | 4 Dec 2026, Greenbelt, Maryland | WSJ, CNN, USA Today, Jerusalem Post (4 Dec) |
| 3 | Death toll in Indonesia's Papua unrest rises to at least 62 killed and 69 injured, with 11,000+ evacuated, per national police spokesman Johnny Eddizon Isir. Unrest began 1 Dec. (Reuters notes it could not independently verify the police account; the 54/2/13 breakdown is not used here because sources disagree on whether it describes the dead or the injured.) | Announced 4 Dec 2026 | Nikkei Asia / Reuters, Al Jazeera, AP, Kyodo (4 Dec) |
| 4 | Militants attack Barrick's Reko Diq copper-gold mine camp in Chagai, Balochistan, and take several hostages including foreign nationals; security forces launch a rescue operation; Barrick confirms the attack. Hostage numbers are unconfirmed (an official says 3–4; the group's claim of 20+ hostages and 50+ killed is unverified and is not used). | Early 5 Dec 2026 | Reuters, Geo TV, Dawn, Arab News (5 Dec) |
| 5 | A US F-16 crashes near the Strait of Hormuz off Oman; the pilot ejects and is rescued by an unmanned surface vessel (drone boat), and is in good condition. Cause is under investigation; reports that it may have been shot down are unconfirmed and are not stated as fact. | 4 Dec 2026 | US Central Command, CNN, WSJ, Al Jazeera (4–5 Dec) |
| 6 | A truck catches fire in the Jikeng Tunnel on the Shenhai Expressway in Fuding, Fujian, trapping 26 people. 22 died at the scene and 4 more later died in hospital — death toll updated to 26 on 5 Dec. | Night of 4–5 Dec 2026 (~23:50, 4 Dec) | Xinhua, CCTV, China Daily (5 Dec), Al Jazeera, SCMP |
| 7 | India's central bank (RBI) unexpectedly raises its benchmark repo rate by 50 basis points to 6.00% (from 5.50%), MPC voting 5–1, to fight inflation above its 6% tolerance limit — the steepest hike since September 2022. | 4 Dec 2026 | Economic Times, Hindu BusinessLine, Business Standard, WSJ (4 Dec) |
| 8 | Venezuelan opposition leader Edmundo González, who landed back in Caracas on 3 Dec after 27 months in exile in Spain, is scheduled to join María Corina Machado at the Virgin of Coromoto pilgrimage in Guanare. | 5 Dec 2026 (return 3 Dec) | MercoPress, EFE via multiple outlets (3–4 Dec) |

## Files

- `main.py` — writes `entry.png` to `/output/entry.png` (stdlib only)
- `entry.png` — the infographic, 1024×1024, 147,066 bytes
- `LICENSE` — MIT

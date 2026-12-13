# tinyTV

Swipe on your phone to move through the TV’s menus. Tap to select, slide to change the volume, or pick an episode and send it straight to the screen. A Mac on your home network handles playback.

[Gallery](#phone-gallery) · [Install](#install) · [Check your TV](#tv-compatibility) · [Architecture](ARCHITECTURE.md) · [Українською](#українською)

<p align="center">
  <img src="docs/screenshots/demo.gif" width="30%" alt="Animated walkthrough of the real phone remote and Kino interface: trackpad swipe, inputs sheet, catalog, film sources, episode picker, and audio sync nudge">
  <img src="docs/screenshots/remote.png" width="30%" alt="Phone remote with gesture trackpad, quick keys, volume slider and dock sheets">
  <img src="docs/screenshots/playback.png" width="30%" alt="Active TV playback on the phone remote with P2P buffer status and Ukrainian audio track selected">
</p>

*Animated walkthrough and remote states captured directly from `remote/web/phone.html` and `remote/web/kino.html` with simulated TV/P2P state, fictional sample titles, and original synthetic posters (no live hardware or copyrighted artwork).*

[Little helpers](https://github.com/edwin0912-00/little-helpers) · [Home use and credits](#home-use)

## Phone gallery

**Pick up where you left off.** Open the catalog while the current video keeps playing. Choose a season, tap the partially watched episode and resume from its saved position. If the TV cannot play the selected format directly, check the other sources before switching.

<table>
  <tr>
    <td align="center" width="33%">
      <img src="docs/screenshots/catalog.png" alt="Kino catalog grid showing synthetic sample titles, UA and 4K flags, and the mini-player strip"><br>
      <sub><b>Browse while watching</b><br>Filter by language or resolution. The mini-player stays within reach.</sub>
    </td>
    <td align="center" width="33%">
      <img src="docs/screenshots/film-detail.png" alt="Film detail sheet showing 4K HDR and 1080p P2P sources with TV direct-play badges and peer counts"><br>
      <sub><b>Film detail &amp; P2P sources</b><br>Check direct playback, size and available peers before choosing a source.</sub>
    </td>
    <td align="center" width="33%">
      <img src="docs/screenshots/episodes.png" alt="Series detail page with season switcher, watched episode checkmarks, and in-progress episode bar"><br>
      <sub><b>Series &amp; episode picker</b><br>The fourth episode is paused at 14:20. A check mark identifies finished episodes.</sub>
    </td>
  </tr>
</table>

## Use the Mac as a remote

<p align="center"><img src="docs/screenshots/mac.png" width="430" alt="The native Mac remote showing a trackpad, volume slider and transport keys"></p>

Paste a video link and choose **ТВ** to play on the television or **Тут** to watch on this Mac. Click the trackpad area to steer the TV menu with the pointer. The Mac panel is a native SwiftUI capture with a simulated connection and no paired device.

## Home use

**Free client for home use only. Intended for non-commercial viewing.** Bring your own media. Only play and share material you have permission to use. P2P playback can upload pieces to other peers and expose your network address to them. Keep the remote on a trusted network.

The [MIT license](LICENSE) covers the client code and permits commercial reuse of that code. It gives you no rights to films, music, posters or catalog data. Each provider has its own terms. See [components and credits](CREDITS.md).

## Keep the picture, change the dub

If one release has the better picture and another has the audio you want, open **Source** and choose them separately. The Mac [aligns the tracks](core/audiosync.py) and [plans the switch](core/switchplan.py) ahead of playback.

<p align="center">
  <img src="docs/screenshots/sources.png" width="32%" alt="Expanded Now Playing player showing 2160p picture source paired with an aligned Ukrainian audio dub and plus or minus 0.1 second sync nudge controls">
</p>

*Expanded Now Playing sheet in `remote/web/kino.html` (synthetic fixture): 4K video paired with an aligned Ukrainian dub (`±0.1 s` fine nudge) and live `68% Ahead` P2P buffer.*

Before matching audio, the releases have to agree on the episode. Try `node tests/match.test.mjs` without a TV. The [test cases](tests/match.test.mjs) accept `S02E18` for episode 18 and reject `S02E06` even when the show and season match.

## TV compatibility

| TV or receiver | Available connection |
|---|---|
| LG, Samsung, Sony and other smart TVs with a DLNA renderer | Local-network playback via UPnP AVTransport. Volume depends on RenderingControl support. |
| Hisense VIDAA | DLNA playback and a paired LAN remote for keys, apps and power on compatible models. |
| Apple TV and AirPlay receivers | Select the receiver in the Apple system player. |
| Chromecast / Google TV and Roku TV | Setup identifies these families. Native Cast and Roku remote control still need device verification. |
| Other displays | Open the tinyTV web receiver in a compatible browser. |

## What it does

| | |
|---|---|
| **TV keys** | Hisense VIDAA over its local MQTT broker (port 36669): keys, volume, power, apps, Wake-on-LAN. The core finds the TV again by MAC after a router restart |
| **Cast to any TV** | DLNA/UPnP to any TV that is a media renderer; the core serves files with HTTP Range |
| **P2P** | Playback buffers from the current position. VideoToolbox can reduce the video bitrate. Temporary streams may be deleted after viewing unless marked to keep |
| **Picture + voice from two sources** | The "Source" sheet: video from one release, the dub from another; the sound is aligned to the picture (`audiosync.py`) and the switch is planned ahead of the buffer, not cut mid-scene |
| **Right episode, right language** | Release names are matched to the episode and the audio language (`tests/match.test.mjs`) |
| **YouTube, files, screen** | yt-dlp; the media library on the core's disks; Mac or core screen on the TV with three latency modes |
| **Watch here** | What plays on the TV also plays in a small always-on-top window on the Mac, or on the phone |
| **Кіно / Discover** | History, bookmarks with resume, lists from IMDb datasets + Wikidata, posters from Wikipedia |
| **Remotes** | `http://tinytv.local` for everyone on the home Wi-Fi, the phone web app, lock screen and Apple Watch (Now Playing), the Mac menu bar panel, Siri Shortcuts; Tailscale for outside home |

Catalog sources and P2P search are **not** part of the core. They are optional providers in [`providers/`](providers/README.md), off by default: `hdrezka`, `trackers`, `tinysearch` (search service + Transmission + MCP connector for coding agents).

## How it fits together

```
 phone / watch / Mac / Siri ──HTTP──►  core on an always-on Mac  ──MQTT TLS :36669──►  Hisense VIDAA
   tinytv.local (:80)                    API :8891, media :8892     ──DLNA──────────────►  any DLNA TV
   Tailscale https :8443 (optional)      engine :8890 (P2P)
                                         tinySearch :8896 + Transmission (optional)
```

Details: [ARCHITECTURE.md](ARCHITECTURE.md).

## Install

On the always-on Mac (macOS 14+, Apple silicon):

```bash
./install.sh --dry-run
```

```bash
./install.sh
```

It checks the Mac and the tools, installs what is missing (asks before Homebrew), builds and signs the apps, starts the services, finds the TV (SSDP, then the Hisense port, MAC from ARP) and prints the remote addresses. It is safe to run again and never overwrites your `config.json`. Options: `--with hdrezka,trackers,tinysearch`, `--pair`, `--tailscale`, `--yes`.

Hisense keys need a one-time pairing with a client certificate that is **not** in this repo: [docs/hisense-pairing.md](docs/hisense-pairing.md). Casting works without it.

Something does not work? Ask your coding agent: it reads [AGENTS.md](AGENTS.md) and the skill [skills/tinytv-setup](skills/tinytv-setup/SKILL.md), where every step has a check command and an expected result (TV discovery, static DHCP, DFS Wi-Fi channels, Wake-on-LAN, pairing, Tailscale).

Linux: the engine (`node engine/server.mjs`), DLNA casting and the web pages run; the Swift core and the menu bar app are macOS only for now.

Cross-source audio alignment requires NumPy in the Python environment used by the core. Some planned source switches and download management also need a local Transmission RPC service. Standard file casting works independently of these features.

## Develop

```bash
scripts/build.sh
```

```bash
node tests/match.test.mjs
```

```bash
python3 scripts/secret-scan.py .
```

More: [CONTRIBUTING.md](CONTRIBUTING.md), [docs/similar-projects.md](docs/similar-projects.md).

## Status

Personal project, used every day on one Hisense 55A56EEVS. Other VIDAA models and other DLNA TVs should work for casting; key control depends on the TV firmware.

---

## Українською

**Безкоштовний клієнт для домашнього некомерційного перегляду.** Використовуйте лише матеріали, на перегляд і поширення яких маєте дозвіл. Під час P2P-відтворення ваш пристрій може передавати частини файлу іншим учасникам. MIT регулює використання коду. Права на контент і правила сервісів діють окремо.

У меню **Джерело** можна взяти відео з одного релізу, а озвучку з іншого. Mac синхронізує доріжки й готує перемикання заздалегідь.

Сумісність залежить від моделі й протоколу. На LG, Samsung, Sony та інших ТВ з DLNA-приймачем доступне мережеве відтворення. На Hisense VIDAA після парування доступні також кнопки пульта. Apple TV та AirPlay-приймач можна обрати в системному плеєрі Apple. Майстер розпізнає Chromecast / Google TV і Roku TV, а підтримку їхнього нативного керування ще потрібно перевірити на пристроях. На інших екранах із сумісним браузером можна відкрити вебприймач tinyTV.

**Один пульт і медіасервер для звичайного ТВ.**

tinyTV ставить один маленький сервер на Мак, що завжди увімкнений. Телефон, Apple Watch і панель у рядку меню Мака стають пультом до всього.

**Що вміє**

1. Кнопки Hisense VIDAA через локальний MQTT (порт 36669). Після перезапуску роутера ядро знаходить ТВ за MAC.
2. Трансляція DLNA на будь-який ТВ, що є медіарендерером.
3. P2P: послідовне завантаження, буфер від секунди ТВ («N% Ahead»), перекодування на GPU для важких файлів.
4. Картинка з одного джерела, озвучка з іншого: звук вирівнюється за картинкою, перехід плануємо наперед.
5. Правильна серія й мова: назви роздач звіряються з серією і мовою звуку (є тести).
6. YouTube, файли з дисків ядра, екран Мака на ТВ, «Дивитись тут» у вікні на Маку чи на телефоні.
7. «Кіно»: історія, закладки з продовженням, «Відкрити» зі списками IMDb і Wikidata.
8. Пульти: `http://tinytv.local` для всіх у домашньому Wi-Fi, телефон, Apple Watch, панель Мака, Siri; Tailscale ззовні.

Джерела каталогів і P2P-пошук не входять у ядро. Це окремі плагіни в `providers/`, вимкнені за замовчуванням.

**Встановлення**

1. `./install.sh --dry-run` - подивитися кроки, нічого не змінюючи.
2. `./install.sh` - поставити все. Повторний запуск безпечний, ваш `config.json` не перезаписується.
3. Для кнопок Hisense: спарити за `docs/hisense-pairing.md`, потім `./install.sh --pair`.
4. Щось не працює - попросіть агента прочитати `AGENTS.md`: там кожен крок має команду перевірки й очікуваний результат.

---

[MIT](LICENSE) © [Edwin Novak](https://github.com/edwin0912-00) · Built with [Claude Code](https://claude.com/claude-code)

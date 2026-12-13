# What runs on your Mac

Edwin Novak wrote the client under [MIT](LICENSE). Thanks to the following maintainers for the tools it connects to. This source distribution contains no films, catalog dumps, client certificates or prebuilt media toolchain.

| Component | Use | License or terms |
| --- | --- | --- |
| [Node.js](https://nodejs.org/) and the [P2P library declared here](engine/package.json) by Feross Aboukhadijeh and contributors | Stream pieces in playback order | MIT for both projects, with separate notices for dependencies |
| [FFmpeg developers](https://ffmpeg.org/legal.html) | Inspect, remux and encode media | LGPL or GPL depending on how the installed binary was built |
| [NumPy contributors](https://numpy.org/) | Compare audio windows | BSD-3-Clause |
| [yt-dlp contributors](https://github.com/yt-dlp/yt-dlp) | Resolve supported web links | Unlicense for the source, packaged dependencies vary |
| [Transmission](https://transmissionbt.com/) | Optional local download manager | Separate GPL software, accessed over RPC |
| [Eclipse Paho](https://github.com/eclipse-paho/paho.mqtt.python) | Optional TV pairing script | EPL-2.0 OR BSD-3-Clause |
| [OpenSSL](https://openssl-library.org/) | Local certificate conversion | Apache-2.0 for version 3 |
| Apple | ScreenCaptureKit, VideoToolbox and macOS frameworks | System software. Virtual display support relies on a private interface |

## Data and access

[IMDb datasets](https://developer.imdb.com/non-commercial-datasets/) are offered for personal, non-commercial use under IMDb’s terms. Thanks to [Wikidata](https://www.wikidata.org/wiki/Wikidata:Licensing) contributors for CC0 structured data. Wikipedia images and posters can have different rights per file. Check each source before reuse.

Optional providers are off by default. You are responsible for access to each service and for permission to share the media. Hisense pairing uses a self-signed TV connection without server certificate verification. Use it only on a trusted home network. Never share a paired app bundle, certificate, session file or the local tools folder.

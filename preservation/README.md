# Five Ralgo works | preservation deposit

13 December 2026 · Conservator 0.4 · [Artist source revision](https://github.com/dali1986/Ralgo-web/tree/c8965b99047170f58fb1ec371f3cb97eccc50a19)

This deposit gives each of five public web works a sealed, independently recoverable package on one archive route. All five are **unsigned**. The original trial remains a historical P0 result. A storage grade requires a custodian signature and evidence of a second route.

| Package | What the repeat test covered | What remains open |
|---|---|---|
| [The Dreaming Fire](fire.zip) | Three frames of the live flame field at 800 × 450 | Loss of WebGL still stops the work. Sound and spontaneous visions need separate checks. |
| [What the Water Kept](water.zip) | Key 0 at frame 6 produced the confluence acknowledgement. The captures include the onset. | Timing and frequency of spontaneous events and the full encounter remain untested. |
| [Illuminations](light.zip) | Opening frames repeated. The internal music bus produced a nonzero signal offline. | No listening test. A separate story replay differed at frame 28, where 4.566% of pixels changed against a 2% limit. Both the passing calibration and the failed comparison are retained. |
| [The Machine Tapestry](tapestry.zip) | All eight requested font styles loaded locally. Three gallery frames repeated with software 2D canvas. | Check against the artist’s intended typography. Original HTML in genesis/data/original/. Fontsource versions and OFL notices in release/fonts/. |
| [Temper](temper.zip) | Three frames after startup in the built-in 2D view. The complete source includes the 3D laboratory. | The default 3D capture timed out on this runner. Recheck on hardware, through fracture and reporting. |

## Access and verification

Download a ZIP using the raw download button on its GitHub file page. Verify the ZIP digest in [SHA256SUMS](SHA256SUMS) before unpacking. The package holds a BagIt directory, an append-only ledger, the unsigned record and OPEN.txt. For an independent check, use the included [Python utility](check.py) with Python 3.10 or later in this directory.

```sh
python3 check.py
```

For playback follow OPEN.txt locally. Use a trusted browser profile and disconnect external networking to rehearse recovery. Work code runs in the browser. Keep genesis unchanged. Use [Conservator 0.4](https://github.com/dali1986/digital-art-persistence/tree/d4c26c83870c65d626173d6315976d6590c84e9f/conservator) for full checks. Its tool version and the browser flags in each package matter. The Tapestry replay used the additional Chromium flag `--disable-accelerated-2d-canvas`. On slower hardware allow sufficient screenshot time. The visual comparison requires block SSIM of at least 0.98 and no more than 2% changed pixels.

The five baseline tests were repeated in one environment with the network blocked outside loopback. Read the test procedures and limitations with the images. They sample the behaviour of the web editions. No certificate of long-term care, signed title, token ownership, transfer of rights or permission to reinterpret the work is implied.

## Care and attribution

The artist is Ralgo. The web work source is unchanged except for the authorised local font links in the Tapestry playback copy. Its source HTML is also retained byte for byte. The artist scores, display instructions, rights notes and provenance need artist confirmation. Third-party materials retain their own terms. Keep future signed records beside the originals and publish only the intended public records. Keep all private keys off GitHub.

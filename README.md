# go.terrace.zone
Short links. Edit `links.tsv` (slug<TAB>url), run `python3 build.py`, commit, push.
Each slug also gets an UPPERCASE alias, so QR codes can use compact alphanumeric mode (e.g. HTTPS://GO.TERRACE.ZONE/CC).
Unknown paths and the root go to terrace.zone.
QR: `python3 qr.py out.png HTTPS://GO.TERRACE.ZONE/SLUG` (needs qrcode + Pillow + Noto Color Emoji; whale centre, ECC M, transparent bg).

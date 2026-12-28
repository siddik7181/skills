"""Write one WAV per line of <voice_dir>/lines.json and print each clip's length.

  python3 -I tts.py <voice_dir> --silent            placeholders, nothing leaves the machine
  python3 -I tts.py <voice_dir> --project <gcp-id>  Google Cloud Text-to-Speech, sends only the line text
"""

import argparse
import base64
import json
import pathlib
import subprocess
import sys
import urllib.request
import wave

parser = argparse.ArgumentParser()
parser.add_argument("voice_dir", type=pathlib.Path)
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--silent", action="store_true")
mode.add_argument("--project")
args = parser.parse_args()
if args.project and "prod" in args.project:
    sys.exit("use a non-production project")

spec = json.loads((args.voice_dir / "lines.json").read_text())
voice = spec["voice"]
if not args.silent:
    token = subprocess.check_output(["gcloud", "auth", "print-access-token"], text=True).strip()

for key, text in spec["lines"].items():
    path = args.voice_dir / f"{key}.wav"
    if args.silent:
        with wave.open(str(path), "wb") as clip:
            clip.setnchannels(1)
            clip.setsampwidth(2)
            clip.setframerate(48000)
            clip.writeframes(bytes(48000))  # half a second
    else:
        body = {
            "input": {"text": text},
            "voice": {"languageCode": "-".join(voice.split("-")[:2]), "name": voice},
            "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 48000},
        }
        request = urllib.request.Request(
            "https://texttospeech.googleapis.com/v1/text:synthesize",
            data=json.dumps(body).encode(),
            headers={
                "Authorization": f"Bearer {token}",
                "x-goog-user-project": args.project,
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(request, timeout=60) as response:
            path.write_bytes(base64.b64decode(json.load(response)["audioContent"]))
    with wave.open(str(path)) as clip:
        print(key, round(clip.getnframes() / clip.getframerate(), 3), text)

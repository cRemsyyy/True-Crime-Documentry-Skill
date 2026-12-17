# Quick fixes

| Problem | Fix |
|---|---|
| `Python 3 is missing` | Install Python 3, then ask the agent to run `bash setup.sh` again |
| `ffmpeg is missing` | Mac: from evermeet.cx/ffmpeg. Windows: `winget install ffmpeg`. Linux: your package manager |
| Download is slow | The narrator model and NASA image download once (~330 MB). Let it finish |
| Wikimedia says "busy" (429) | Wait a minute and retry. Don't hammer the API |
| Text cut off in a still | Ask the agent to run `STILLS=1,5,9 python3 engine/render.py . /tmp/st` and fix the frames |
| Wrong year on a map | Historical borders change names. Use the name from historical-basemaps for that year |
| Voice out of sync | Re-run `tools/transcribe.py vo.wav words.json` and re-cue with `T('phrase')` |

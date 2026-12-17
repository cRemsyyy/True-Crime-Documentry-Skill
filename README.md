# True Crime Documentry Skill

Free skill for **Claude Code, OpenCode, Codex** and other coding agents.

Give your agent a topic. It writes the script, finds real public-domain images, makes a satellite map, adds a free narrator and score, renders an MP4, and hands you the upload pack.

**Made by [@nhremii on Instagram](https://www.instagram.com/nhremii/).**

![How the skill works](docs/images/pipeline.png)

## What you get

- A finished, voiced, edited documentary video (any length)
- A **60-90 second preview first** — you approve before the full film
- Real paintings and photos, credited on screen
- A real NASA satellite map that flies to every place named
- Cartoon scenes with a recurring guide, speech bubbles and reaction close-ups
- Free offline narrator (or drop in your own ElevenLabs MP3)
- An original generated score — no copyright claims
- Titles, description, chapters, tags, pinned comment, thumbnail ideas
- A separate 30-45 second Short script

## What it actually does

![On-screen layers](docs/images/layers.png)

| Layer | What it is |
|---|---|
| **Cartoon** | Thick outlines, big eyes, era costumes, jokes in speech bubbles, a guide called Quill |
| **Map** | Real Earth. Country fills red, routes glow, pins and year cards appear when a place is named |
| **Real images** | Public-domain art and photos in a wobbly frame, faces circled, credits shown |
| **Sound** | Free narrator + generated score. Drops under the cold open, drums under wars, hits on turns |

It also has a **Bloodline** for royal families or a line of owners: one thick line through every ruler, crown on the tip, killed rulers crossed out.

Works for a **case**, a **person**, a **dynasty**, a city, a brand, a food, an invention or a secret society.

### Example source images used by the demo project

| House | Cellar | Family | Portrait |
|---|---|---|---|
| ![Ipatiev House](docs/images/demo-house.jpg) | ![Cellar](docs/images/demo-cellar.jpg) | ![Family](docs/images/demo-family.jpg) | ![Nicholas](docs/images/demo-portrait.jpg) |

Public-domain historical images from the included `examples/` project.

## Install

You need **Python 3** and **ffmpeg**. The agent installs the Python packages and downloads the free narrator voice once (about 330 MB). First run takes a few minutes.

### Claude Code

```bash
git clone https://github.com/cRemsyyy/True-Crime-Documentry-Skill.git
mkdir -p ~/.claude/skills
cp -R True-Crime-Documentry-Skill/entire-history-studio ~/.claude/skills/entire-history-studio
```

Then open Claude Code and say:

> Use the entire-history-studio skill. Set it up for me.

### OpenCode

```bash
git clone https://github.com/cRemsyyy/True-Crime-Documentry-Skill.git
mkdir -p ~/.config/opencode/skills
cp -R True-Crime-Documentry-Skill/entire-history-studio ~/.config/opencode/skills/entire-history-studio
```

Then type:

> @entire-history-studio set up the studio, then make a 60 second preview about [topic].

### Codex / other agents

```bash
git clone https://github.com/cRemsyyy/True-Crime-Documentry-Skill.git
mkdir -p .agents/skills
cp -R True-Crime-Documentry-Skill/entire-history-studio .agents/skills/entire-history-studio
```

Add one line to your `AGENTS.md`:

```md
Use `entire-history-studio` from `.agents/skills/` for documentary video requests.
```

## First video — copy this

> Use the entire-history-studio skill.
> Make a **60-90 second preview** about **[topic]**.
> True-crime tone. Cold open on **[strangest true moment]**.
> Use real public-domain images and the satellite map.
> Show me the preview before rendering the full film.

The agent then:

1. Asks how long the full film should be
2. Writes `sources.md` for every date, name and quote
3. Writes the script and waits for your OK
4. Renders the preview
5. After approval: renders the full film, checks every frame, delivers the upload pack

## The rules it follows

- A map every time a place is named. Never fake a location.
- Real art and photos only — public domain or free licence, credited.
- No blood. For deaths and crimes: cut to a real photo, stay calm.
- What is on screen matches the words being said at that moment.
- Script pace: about 145 words a minute.
- Always preview first. Always check credits before upload.

## Folder map

```text
entire-history-studio/
├── SKILL.md          # the skill instructions
├── setup.sh          # installs everything
├── engine/           # toon, satmap, audio, render, timeline, history
├── tools/            # voice, word timings, photo search, contact sheet
├── assets/           # fonts (OFL) + Natural Earth countries
└── examples/         # japan + romanovs demo projects
docs/images/          # tutorial images
```

## Short FAQ

**Do I need to pay?**
No. The narrator, images, map and music are free.

**Can I make money from the videos?**
Yes. Make your own videos and monetise them. Please don't resell or re-upload the skill itself — share this repo instead.

**Can I use my own voice?**
Yes. Export an MP3 and tell the agent to use it instead of the free narrator.

**Why a preview first?**
Full films take time and tokens. The preview lets you fix the style before the long render.

## Credits

- **Skill, tutorial and packaging:** [@nhremii on Instagram](https://www.instagram.com/nhremii/)
- **Engine:** [Entire History Studio by Money Mastery Hub](https://github.com/MoneyMasteryHub/free-claude-video-skills) — free for making videos, not for resale. See [CREDITS.md](CREDITS.md).
- Satellite imagery: NASA Blue Marble (public domain)
- Historical borders: historical-basemaps by A. Ourednik
- Map data: Natural Earth (public domain)
- Fonts: Inter, Cinzel, Cormorant Garamond, IBM Plex Mono, Lilita One, Patrick Hand (OFL)

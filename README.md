# Verse

My own JARVIS, built in public. One new ability every Tuesday.

I have written code for 16 years. Now I am building a personal AI assistant with Claude Code, and showing every prompt, every line, and every time the AI gets it wrong.

Watch the series on YouTube: https://www.youtube.com/@CodeCutCreate

## Season 1

| Ep | Ability | Tag |
|---|---|---|
| 1 | The Brain: answers from my notes, names its source, remembers | `ep01-brain` |
| 2 | Voice: talk to it, it talks back. Free, runs on your Mac | `ep02-voice` |
| 3 | Hands: controls my computer | coming |
| 4 | Skills | coming |
| 5 | Night shift: works while I sleep | coming |
| 6 | Team of agents | coming |
| 7 | The bill: real cost, then $0 | coming |
| 8 | Ship it: install your own | coming |

## Try Verse (Ep 1: The Brain)

Verse knows **your day**: your routine, your habits and how you like to be answered. It checks the time, answers only from what you taught it, names the file it used, and says "I don't know yet" instead of guessing.

You need [Claude Code](https://claude.com/claude-code).

```bash
git clone https://github.com/codecutcreate/verse.git
cd verse
cp memory/index.example.md memory/index.md
cp memory/routine.example.md memory/routine.md
cp memory/style.example.md memory/style.md
printf '# Me\n\n' > memory/me.md
claude
```

Edit `memory/routine.md` with your real day. Then ask:

- `Should I start a big new task right now?`: checks the time against your routine, names `memory/routine.md`
- `When should I do deep work tomorrow?`
- `What's my favorite movie?`: "I don't know yet. It's not in your notes." No guessing.
- `remember this: keep your answers to two lines`: saved to `memory/style.md`, used from the next answer on
- Quit, run `claude` again, and ask anything: it still follows the style rule

Your real memory never leaves your machine: `memory/*` is git-ignored except the examples.

### How it works

| File | Job |
|---|---|
| `CLAUDE.md` | Verse's rules: answer only from notes, always name the source, say "I don't know yet" |
| `memory/index.md` | One line per topic. Read first, so Verse opens only what it needs |
| `memory/style.md` | How you want answers. Read before every answer |
| `memory/routine.md` | Your day. Used for anything about "now" or "today" |
| `memory/<topic>.md` | Other facts, one file per topic |
| `.claude/skills/remember/` | The `/remember` skill that files new facts and updates the index |

No vector database: for a few hundred notes, plain files are simpler, free, and readable. See `brain/samples/decisions/plain-files-over-vector-db.md`.

## Talk to Verse (Ep 2: Voice)

Hands-free: just talk. It hears you, answers from your memory, and says the answer out loud. The source still shows on screen.

| Part | Tool | Cost |
|---|---|---|
| Ears | [faster-whisper](https://github.com/SYSTRAN/faster-whisper), runs locally | free |
| Brain | Claude Code in this folder, same rules and memory as typing | your Claude plan |
| Voice | macOS `say` (built in) | free |

Needs a Mac, Python 3.10+ and ffmpeg (`brew install ffmpeg`).

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python talk.py
```

Ask "Should I go to the gym right now?" Say "goodbye" to stop. The first run downloads the speech model (about 480 MB).

Settings (environment variables): `VERSE_VOICE` (default `Daniel`, list voices with `say -v '?'`), `VERSE_STT_MODEL` (default `small`), `VERSE_MODEL` (default `sonnet`), `VERSE_MIC_LEVEL` (raise it in a noisy room).

Why it answers in about 8 seconds and not 20: before every answer Verse reads its style file, its index and the clock. `talk.py` hands those over up front, so Verse only opens the one topic file it needs.

## Give Verse hands (Ep 3: Hands)

Ask by voice ("clean my Desktop", "what's on my calendar tomorrow?", "open YouTube Studio") and Verse does it through one small script, `./hands`. That script is the only way it can touch your Mac:

- Files only inside `~/Desktop` and `~/Downloads` (change with `VERSE_HANDS_ROOTS`).
- Deleting means the macOS Trash, never `rm`, and only after **you** say "yes". `talk.py` checks your yes in code. The AI can't confirm it.
- Passwords, Keychain, banking and wallet apps are blocked.
- Every action is logged in `memory/hands.log`.

```bash
./hands                 # list the commands
python3 test_hands.py   # check the safety rules
```

The first calendar request asks macOS for permission to control Calendar.

## Give Verse a face (Ep 4: Face)

A green HUD in its own Mac window. It shows what Verse heard, what it answers and everything it does: green = done, yellow = waiting for your yes, red = refused.

```bash
make setup   # first time, or again to add the new window package
make face    # opens the window, hands limited to a test Desktop in ~/Code/hands-test
```

Prefer a browser? Run `make talk` and open http://localhost:8765. The page is one file, `face.html`, and only your Mac can open it. Change the port with `VERSE_FACE_PORT`.

## Privacy

Real notes and memory never leave my machine. Only `brain/samples/` is public (see `.gitignore`).

Want something like this built for your business? https://singhverse.com

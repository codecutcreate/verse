# Verse

My own JARVIS, built in public. One new ability every Tuesday.

I have written code for 16 years. Now I am building a personal AI assistant with Claude Code, and showing every prompt, every line, and every time the AI gets it wrong.

Watch the series on YouTube: https://www.youtube.com/@CodeCutCreate

## Season 1

| Ep | Ability | Tag |
|---|---|---|
| 1 | The Brain: answers from my notes, names its source, remembers | `ep01-brain` (Dec 15) |
| 2 | Voice | coming |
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

## Privacy

Real notes and memory never leave my machine. Only `brain/samples/` is public (see `.gitignore`).

Want something like this built for your business? https://singhverse.com

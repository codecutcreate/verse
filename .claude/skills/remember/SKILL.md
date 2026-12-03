---
name: remember
description: Save a fact Manpreet wants Verse to remember long-term. Use when he says "remember", "remember this", "don't forget", "note that", or runs /remember.
---

# Remember

Memory is a small index plus one file per topic, so Verse only reads what it needs.

1. Read `memory/index.md`.
2. Pick the topic file that fits the fact:
   - `routine.md`: his day: wake-up, gym, work hours, focus time, walks, weekends, meals
   - `style.md`: how he wants Verse to answer (tone, length, language)
   - `me.md`: everything else about him: tools, likes, dislikes, habits
   If none fits, create a new one with a short kebab-case name, e.g. `memory/goals.md`.
3. Add the fact as one bullet with today's date: `- 2026-12-05: Always uses pnpm, never npm.`
4. If the fact **replaces** an older one (e.g. a changed time or preference), delete the old bullet and mention it in your reply.
5. If you created a new file, add one line for it to `memory/index.md`: `- goals.md: what Manpreet is working towards`
6. Reply in one line: `Saved to memory/<file>.`

Refuse to save passwords, API keys, tokens or other secrets. Say why in one line.
Don't save facts about his family or other people. Say so in one line.

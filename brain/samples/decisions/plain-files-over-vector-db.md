# Decision: plain Markdown files, no vector database (Verse memory)

- **Date:** 2026-12-01
- **Decision:** Verse remembers with Markdown files: `memory/index.md` + one file per topic.
- **Why:**
  - A few hundred notes are fast to search with plain text search. No embeddings, no server, $0.
  - You can open the memory and read or fix it by hand.
  - One index + topic files means Verse reads only what it needs, so cost stays flat as memory grows.
- **Rejected:** one big `memory.md` (gets slow and confused by day 100), and a vector database (overkill at this size).
- **Revisit when:** notes pass ~2,000 files or answers start missing things that are in the notes.

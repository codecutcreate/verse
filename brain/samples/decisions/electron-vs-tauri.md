# Decision: Electron vs Tauri for a desktop video tool

> Sample note. Replace with your own decision records.

- **Date:** 2026-11-10
- **Decision:** Electron.
- **Why:**
  - FFmpeg ships as a plain binary next to the app; spawning it from Node is simple and well documented.
  - The team already knows React + Node, so no Rust learning curve before shipping.
  - Mature auto-update and code-signing tooling (electron-builder).
- **Cost we accepted:** bigger installer (~150 MB) and more RAM than Tauri.
- **Revisit when:** installer size becomes a top complaint, or the UI layer gets simple enough to port.

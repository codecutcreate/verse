# Snippet: find silences in a video with FFmpeg

```bash
ffmpeg -i input.mp4 -af silencedetect=noise=-35dB:d=0.5 -f null - 2>&1 | grep silence_
```

- `noise=-35dB`: anything quieter counts as silence. Use -30dB for noisy rooms.
- `d=0.5`: only report gaps of 0.5 s or longer.
- Output lines: `silence_start: 12.3` / `silence_end: 13.1 | silence_duration: 0.8`.

"""Talk to Verse. Hands-free: speak, it answers out loud. Everything but the brain runs on this Mac.

  ears:  faster-whisper (local speech-to-text)
  brain: Claude Code in this folder (same CLAUDE.md rules and memory as typing)
  voice: macOS `say` (built in, free)

Run:  .venv/bin/python talk.py            # listen on the mic
      .venv/bin/python talk.py q1.wav ...  # answer recorded questions (testing, demos)
Say "goodbye" to stop.
"""
import json, os, re, subprocess, sys, time
import numpy as np

SR = 16000
VOICE = os.environ.get("VERSE_VOICE", "Jamie (Premium)")  # free natural voice; download in Read & Speak. Missing voices fall back to the default
STT_MODEL = os.environ.get("VERSE_STT_MODEL", "small")    # bigger = more accurate, slower
START_RMS = float(os.environ.get("VERSE_MIC_LEVEL", "0.012"))  # loudness that counts as speech
END_SILENCE = 1.0   # seconds of quiet that ends a question
MAX_SECONDS = 20
HOTWORDS = os.environ.get("VERSE_HOTWORDS", "Verse, chai")  # words Whisper should expect; keep it short, long lists make it worse

MODEL = os.environ.get("VERSE_MODEL", "sonnet")
SPOKEN = ("You are answering out loud, through a speaker. Reply in plain spoken English: "
          "at most 25 words, like a friend talking. No markdown, no lists, no emoji, no caveats. "
          "Still end with the Source: line(s) as usual; they are shown on screen, not spoken.")
TOOLS = "Read,Grep,Glob,Bash(date),Bash(./hands:*),Edit(memory/**),Write(memory/**)"
YES = re.compile(r"^\W*(yes|yeah|yep|do it|go ahead|sure|okay|ok)\b", re.I)
NO = re.compile(r"^\W*(no|nope|don'?t|cancel|stop|leave)\b", re.I)

GREEN, DIM, BOLD, RESET = "\033[32m", "\033[2m", "\033[1m", "\033[0m"


def listen(sd):
    """Wait for speech, record until the speaker stops. Returns float32 audio at 16 kHz."""
    block = int(SR * 0.05)
    got, quiet, talking = [], 0.0, False
    with sd.InputStream(samplerate=SR, channels=1, dtype="float32", blocksize=block) as mic:
        while True:
            x, _ = mic.read(block)
            x = x[:, 0]
            loud = np.sqrt(np.mean(x ** 2)) > START_RMS
            if not talking:
                got = (got + [x])[-6:]  # keep 0.3 s before speech starts
                if loud:
                    talking = True
                    print(f"{DIM}  ● hearing you…{RESET}", end="\r", flush=True)
                continue
            got.append(x)
            quiet = 0.0 if loud else quiet + 0.05
            if quiet >= END_SILENCE or len(got) * 0.05 >= MAX_SECONDS:
                return np.concatenate(got)


def load_wav(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def preload():
    """Hand Verse what it reads before every answer, so it skips those round trips. Topic files it still opens itself."""
    now = time.strftime("%A %d %B %Y, %I:%M %p")
    files = "".join(f"\n--- memory/{f} ---\n" + open(f"memory/{f}").read() for f in ("style.md", "index.md") if os.path.exists(f"memory/{f}"))
    return f"{SPOKEN}\nIt is now {now}. You do not need to run `date`. Already read for you:{files}"


def ask_verse(text, session):
    # project settings only: your personal Claude Code plugins and hooks stay out of Verse
    cmd = ["claude", "-p", text, "--model", MODEL, "--setting-sources", "project,local", "--output-format", "json", "--append-system-prompt", preload(), "--allowedTools", TOOLS]
    if session:
        cmd += ["--resume", session]
    out = subprocess.run(cmd, capture_output=True, text=True)
    try:
        res = json.loads(out.stdout)
    except json.JSONDecodeError:
        return "Sorry, my brain didn't answer. Check the terminal.", [], session
    lines = res.get("result", "").strip().splitlines()
    sources = [l.strip() for l in lines if l.strip().startswith("Source:")]
    answer = " ".join(l.strip() for l in lines if l.strip() and not l.strip().startswith("Source:"))
    return answer, sources, res.get("session_id", session)


SAVE_DIR = os.environ.get("VERSE_SAVE_AUDIO")  # set to a folder to save each answer as audio instead of playing it
said = 0


def speak(text):
    global said
    clean = re.sub(r"[*_`#>]", "", text)  # never read markdown symbols out loud
    said += 1
    print(f"{DIM}  🔊 speaking…{RESET}", end="\r", flush=True)
    if not SAVE_DIR:
        subprocess.run(["say", "-v", VOICE, clean])
    else:  # demo recording: save the voice, and wait as long as it would talk so the screen keeps real pace
        path = os.path.join(SAVE_DIR, f"verse-{said:02d}.aiff")
        subprocess.run(["say", "-v", VOICE, "-o", path, clean])
        time.sleep(len(load_wav(path)) / SR)
    print("\033[2K", end="\r")  # clear the "speaking" line


def main():
    import logging, ctranslate2
    ctranslate2.set_log_level(logging.ERROR)  # keep speed tips off the screen
    from faster_whisper import WhisperModel
    files = sys.argv[1:]
    print(f"{DIM}Loading ears ({STT_MODEL})…{RESET}")
    ears = WhisperModel(STT_MODEL, device="cpu", compute_type="int8")
    sd = None if files else __import__("sounddevice")
    session, done_note = None, ""
    print(f"{BOLD}{GREEN}Verse is listening.{RESET} {DIM}Talk any time. Say \"goodbye\" to stop.{RESET}\n")
    for i in range(10 ** 9):
        if files:
            if i >= len(files):
                break
            audio = load_wav(files[i])
            print(f"{DIM}  ● hearing you…{RESET}", end="\r", flush=True)
            time.sleep(len(audio) / SR)  # a recorded question takes as long as a spoken one
        else:
            print(f"{DIM}  ○ listening…   {RESET}", end="\r", flush=True)
            audio = listen(sd)
        segs, _ = ears.transcribe(audio, language="en", beam_size=1, vad_filter=True, hotwords=HOTWORDS)
        heard = re.sub(r"\bverse\b", "Verse", " ".join(s.text.strip() for s in segs).strip())
        if not heard:
            continue
        print(f"{BOLD}You:{RESET}   {heard}          ")
        if re.search(r"\b(goodbye|good bye|stop listening)\b", heard, re.I):
            speak("Goodbye.")
            break
        if os.path.exists("memory/.hands-pending.json") and (YES.search(heard) or NO.search(heard)):
            # the yes/no for a delete is checked here, by code, never by the AI
            out = subprocess.run(["./hands", "confirm" if YES.search(heard) else "cancel"], capture_output=True, text=True,
                                 env={**os.environ, "VERSE_HUMAN": "1"})
            answer = (out.stdout or out.stderr).strip()
            print(f"{BOLD}{GREEN}Verse:{RESET} {answer}\n")
            speak(answer)
            done_note = f"(Done since your last reply: {answer}) "  # Verse didn't see this happen; tell it
            continue
        print(f"{DIM}  … thinking{RESET}", end="\r", flush=True)
        t = time.time()
        answer, sources, session = ask_verse(done_note + heard, session)
        done_note = ""
        print(f"{BOLD}{GREEN}Verse:{RESET} {answer}")
        for s in sources:
            print(f"       {GREEN}{s}{RESET}")
        print(f"{DIM}       ({time.time() - t:.1f}s){RESET}\n")
        speak(answer)  # blocking, so Verse never hears itself


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()

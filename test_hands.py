"""Self-check for ./hands safety rules, in a throwaway folder. Run: python3 test_hands.py"""
import os, subprocess, tempfile

HANDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hands")
root = tempfile.mkdtemp()
env = {**os.environ, "VERSE_HANDS_ROOTS": root, "VERSE_HANDS_STATE": tempfile.mkdtemp()}  # never write to the real log
run = lambda *a, human=False: subprocess.run([HANDS, *a], capture_output=True, text=True,
                                             env={**env, "VERSE_HUMAN": "1"} if human else env)
for n in ("a.dmg", "b.png", "notes.txt"):
    open(os.path.join(root, n), "w").close()

assert "REFUSED" in run("ls", os.path.expanduser("~")).stderr                       # outside the roots
assert "REFUSED" in run("open", "Keychain Access").stderr                          # private apps blocked
assert "REFUSED" in run("trash", "/etc/hosts").stderr
assert "Moved 1" in run("move", f"{root}/notes.txt", f"{root}/Docs").stdout
assert os.path.exists(f"{root}/Docs/notes.txt")
assert "WAITING FOR YES" in run("trash", f"{root}/a.dmg").stdout
assert "REFUSED" in run("confirm").stderr and os.path.exists(f"{root}/a.dmg")      # the AI can't confirm
assert "left them alone" in run("cancel", human=True).stdout and os.path.exists(f"{root}/a.dmg")
run("trash", f"{root}/a.dmg")
assert "Moved 1 files to the Trash" in run("confirm", human=True).stdout and not os.path.exists(f"{root}/a.dmg")
print("hands: all safety checks pass")

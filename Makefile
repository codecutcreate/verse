# Short commands, run from this folder:  make talk
PY = .venv/bin/python
SANDBOX = $(HOME)/Code/hands-test/Desktop

talk:        ## talk to Verse (real Desktop and Downloads)
	$(PY) talk.py

safe:        ## talk to Verse, hands limited to a test Desktop folder
	mkdir -p $(SANDBOX)
	VERSE_HANDS_ROOTS=$(SANDBOX) $(PY) talk.py

face:        ## Verse in its own window (hands limited to a test Desktop)
	mkdir -p $(SANDBOX)
	VERSE_WINDOW=1 VERSE_HANDS_ROOTS=$(SANDBOX) $(PY) talk.py

test:        ## check the hands safety rules
	python3 test_hands.py

log:         ## what Verse did on this Mac
	tail -20 memory/hands.log

voices:      ## installed natural voices (Premium / Enhanced)
	say -v '?' | grep -iE "premium|enhanced" || echo "None yet: System Settings > Accessibility > Read & Speak > System Voice (i)"

setup:       ## first time only: install the Python packages
	python3 -m venv .venv && $(PY) -m pip install -r requirements.txt

help:
	@grep -E '^[a-z]+:.*##' Makefile | sed 's/:.*##/ -/'

.PHONY: talk face safe test log voices setup help

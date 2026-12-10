# Lighthouse Relay

A short original Python text adventure for MLH Global Hack Week: Open Source Week.
Gather lamp oil and protect the lantern before a storm hits the harbor. Choices lead to
four endings through one deterministic game engine.

```sh
python3 lighthouse_relay.py
python3 lighthouse_relay.py --route shore,brace,light
python3 lighthouse_relay.py --route stairs,brace,light
python3 lighthouse_relay.py --route shore,hurry,light
python3 lighthouse_relay.py --route stairs,hurry,signal
python3 -m unittest -v
```

An unfinished route exits with status 2. Invalid scripted choices also return
status 2 with an argparse error describing the allowed choices.

GitHub Copilot generated the initial script. The final version adds graceful handling
for end-of-input and tests the distinct endings and the command-line interface.

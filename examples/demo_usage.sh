#!/usr/bin/env bash
set -e
python main.py --help
python main.py -i data/notes.json -o data/output.json --mode process --tag python
python main.py -i data/notes.json --mode analyze --keyword Python
python main.py -i data/notes.json --mode stats

#!/usr/bin/env bash
python main.py -i data/input.txt --mode process --min-value 10 --max-value 20 -o data/output.txt
python main.py -i data/input.txt --mode analyze --outlier-threshold 50
python main.py -i data/input.txt --mode stats -v
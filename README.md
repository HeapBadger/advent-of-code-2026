# 🎄 Advent of Code 2026 Solutions

![Build Status](https://github.com/HeapBadger/advent-of-code-2026/actions/workflows/main.yml/badge.svg)

My solutions to Advent of Code 2026, written in Python.

Advent of Code is created by Eric Wastl. This repository is an independent project and is not affiliated with or endorsed by Advent of Code.

## 📁 Project Structure

```text
.
├── data/           # Puzzle input files
├── solutions/      # Individual day solutions
├── utils/          # Shared utility functions
├── main.py         # Run all solutions
└── README.md
```

## 🛠️ Usage

### Requirements

- Python 3.11+
- No external dependencies (standard libraries only)

Note: each puzzle input needs to be added as:

```text
.
├── data/           # Puzzle input files
    ├── day_one.txt
    ├── day_two.txt
    ├── etc.
```

### Run All Days

```bash
cd advent-of-code-2026
python3 main.py
```

### Run Individual Days

```bash
cd advent-of-code-2026
python3 -m solutions.day_one
```

Replace `day_one` with the desired day.

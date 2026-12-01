# Python Practice

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-brightgreen)

Exercises, exam solutions and small projects from my programming course at a vocational school (専門学校) in Japan — covering Python fundamentals, working with files and web APIs, and an introductory data-analysis project.

## Highlights

- **[Titanic data analysis](Titanic/)** — a hands-on workshop exploring the Titanic dataset in Jupyter: cross-analysis of survival by class, sex and age, with a written report (PDF).
- **Chapter exercises (ch3–ch6)** — fundamentals through to real file and API work: JSON, CSV and text processing, and HTTP requests with `requests`.
- **Exam solutions** — timed practice exams, including an interactive variant.

## Repository structure

| Folder | Contents |
|--------|----------|
| `ch3/` | Chapter 3 — Python fundamentals: variables, conditionals, loops, functions |
| `ch4/` | Chapter 4 — Web APIs and HTTP requests |
| `ch5/` | Chapter 5 — Reading and writing JSON, CSV and text files |
| `ch6/` | Chapter 6 — Further exercises |
| `exams/` | Exam solutions (Exam 10, 11, 12, 14) |
| `Titanic/` | Data-analysis workshop: notebook, dataset and report |
| `misc/` | Extra practice: algorithms, image handling, small scripts |
| `py/` | Image files used by the image-processing exercises |

## Getting started

```bash
git clone https://github.com/bibekdanuwar/python.git
cd python
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running the code

Most scripts read their data files by name, so run each one from inside its own folder:

```bash
cd ch5
python3 5-2-3.py
```

Notebooks (`.ipynb`) open in Jupyter or VS Code:

```bash
cd Titanic
jupyter notebook titanic_workshop.ipynb
```

## Tech stack

- Python 3
- `requests` — HTTP and web APIs
- `Pillow` — image processing
- Jupyter Notebook — data analysis

## Author

**Bibek Danuwar** — [@bibekdanuwar](https://github.com/bibekdanuwar)

## License

Released under the [MIT License](LICENSE).

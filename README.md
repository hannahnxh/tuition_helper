# YAYTuition — Singapore MOE Secondary Math Tuition Dashboard
### Built with Python + Streamlit

---

## Quick Start

```bash
# 0. Install poppler (required for PDF page rendering)
# macOS:
brew install poppler
# Ubuntu/Debian:
sudo apt-get install poppler-utils

# 1. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

Opens at **http://localhost:8501**

---

## Setup: Anthropic API Key

The Paper Analyser uses Claude AI to read scanned exam papers.

1. Get an API key at https://console.anthropic.com
2. Open the app → go to **Settings** → paste your key → Save
3. Your key is stored in `data/.apikey` (gitignored)

---

## Features

### Students
- Add students with their Secondary level (Sec 1–5)
- Log test scores with date and **multiple topics** per test
- Track topic mastery across all MOE Secondary Math topics using a 0–5 scale (Weak → Mastered)
- See overall average and grade (A–F) at a glance

### Paper Analyser
- Upload a scanned PDF or image (JPG, PNG) of any Singapore exam paper
- Claude reads the paper and automatically:
  - Extracts every question and sub-part
  - Tags each question to the correct MOE syllabus topic
  - Identifies marks allocated per question
  - Embeds figures from the original paper
- All extracted questions are saved to the Question Bank

### Question Bank
- Browse all extracted questions organised by MOE topic
- Filter by stream, subject, level, and topic
- Search by keyword or paper name
- View figures and solutions inline

### Practice Papers
- Select questions from the Question Bank using filters (stream / subject / level / topic)
- Questions are grouped by base number so sub-parts (4i, 4ii) stay together
- Select individual questions or an entire question group at once
- Save a named practice paper
- Generate a print-ready HTML file with all questions, figures, topic chips, and marks embedded
- Open the HTML in any browser → click **Save as PDF** to export

### Syllabus
- Browse the full MOE O-Level Mathematics syllabus by stream, subject, and level
- View learning outcomes, key concepts, common mistakes, and exam tips for each topic
- Download the complete formula sheet as a `.txt` file

### Settings
- Manage your Anthropic API key
- Import a backup file to restore all data

---

## Data & Backup

All data is stored locally in the `data/` folder:

| File | Contents |
|---|---|
| `data/students.json` | Student records, scores, and mastery levels |
| `data/qbank.json` | Questions extracted from uploaded papers |
| `data/practice_papers.json` | Saved practice papers |
| `data/images/` | Page images extracted from uploaded PDFs |
| `data/.apikey` | Anthropic API key (gitignored — never commit) |

**To back up:** Click **Export Backup** in the sidebar → save the JSON to Google Drive.

**To restore:** Go to **Settings → Import Backup** and select your backup file.

---

## Project Structure

```
yay_math/
├── app.py                # Main Streamlit app (all pages)
├── topics.py             # MOE syllabus topic list and formula sheet
├── storage.py            # JSON file read/write helpers
├── claude_api.py         # Anthropic API call for paper analysis
├── pdf_render.py         # PDF → page image rendering (pdftoppm)
├── paper_export.py       # Practice paper HTML export
├── syllabus.py           # MOE syllabus data
├── requirements.txt
├── README.md
└── data/                 # Auto-created on first run
    ├── students.json
    ├── qbank.json
    ├── practice_papers.json
    ├── images/
    └── .apikey
```

---

## MOE Syllabus Topics

**Numbers & Algebra**
Integers & Real Numbers · Ratio/Rate/Proportion · Percentage · Algebraic Expressions · Linear Equations & Inequalities · Quadratic Equations · Indices & Surds · Logarithms · Polynomials · Sequences & Series · Functions & Graphs

**Geometry & Measurement**
Angles & Triangles · Congruence & Similarity · Pythagoras & Trigonometry · Mensuration · Coordinate Geometry · Vectors · Transformations

**Statistics & Probability**
Statistical Diagrams · Averages & Spread · Probability · Permutations & Combinations

---

## Project Structure

```
mathtrack_streamlit/
├── app.py            # Main Streamlit app (all pages)
├── topics.py         # MOE syllabus topic list
├── storage.py        # JSON file read/write helpers
├── claude_api.py     # Anthropic API call for paper analysis
├── requirements.txt
├── README.md
└── data/             # Auto-created on first run
    ├── students.json
    ├── qbank.json
    └── .apikey
```
# tuition_helper


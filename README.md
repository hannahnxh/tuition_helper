# MathTrack — Singapore MOE Secondary Math Tuition Dashboard
### Built with Python + Streamlit

---

## Quick Start

```bash
# 0. Install ImageMagick (required for PDF page rendering)
# macOS:
brew install imagemagick
# Ubuntu/Debian:
sudo apt-get install imagemagick

# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Run the app
streamlit run app.py
```

Opens at **http://localhost:8501**

---

## Setup: Anthropic API Key

The Paper Analyser uses Claude AI to read scanned exam papers.

1. Get a free API key at https://console.anthropic.com
2. Open the app → go to **Settings** → paste your key → Save
3. Your key is stored in `data/.apikey` (gitignored)

---

## Features

### 👨‍🎓 Students
- Add students with their Secondary level (Sec 1–5)
- Log test scores with date and topic
- Track topic mastery across all MOE Secondary Math topics using a 0–5 scale
- See overall average and grade (A–F) at a glance

### 📄 Paper Analyser
- Upload a scanned PDF or image (JPG, PNG) of any Singapore exam paper
- Claude reads the paper and automatically:
  - Extracts every question and sub-part
  - Separates questions from solutions
  - Tags each question to the correct MOE syllabus topic
  - Identifies marks allocated
- All extracted questions are saved to the Question Bank

### 🗂️ Question Bank
- Browse all extracted questions organised by MOE topic
- Search by keyword or filter by topic
- Expand any question to view its solution

### ⚙️ Settings
- Manage your Anthropic API key
- Import a backup file to restore data

---

## Data & Backup

All data is stored locally in the `data/` folder:
- `data/students.json` — student records, scores, and mastery levels
- `data/qbank.json` — extracted questions from uploaded papers
- `data/.apikey` — your Anthropic API key (never commit this)

**To back up:** Click **Export Backup** in the sidebar to download a JSON file, then upload it to Google Drive.

**To restore:** Go to **Settings → Import Backup** and select your backup file.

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
# tuition_helper

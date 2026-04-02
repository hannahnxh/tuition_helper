"""
JSON file-based storage.
Students  → data/students.json
Questions → data/qbank.json
Page imgs → data/images/<slug>_p<N>.png  (only stored when hasFigure questions exist)
"""

import json, re
from datetime import datetime
from pathlib import Path

DATA_DIR      = Path(__file__).parent / "data"
STUDENTS_FILE = DATA_DIR / "students.json"
QBANK_FILE    = DATA_DIR / "qbank.json"
PAPERS_FILE   = DATA_DIR / "practice_papers.json"
IMAGES_DIR    = DATA_DIR / "images"


def _ensure():
    DATA_DIR.mkdir(exist_ok=True)
    IMAGES_DIR.mkdir(exist_ok=True)

def _ts():
    return int(datetime.now().timestamp() * 1000)

def _slug(title: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "_", title)[:40].strip("_") or "paper"


# ── Students ──────────────────────────────────────────────────────────────────

def load_students():
    _ensure()
    return json.loads(STUDENTS_FILE.read_text()) if STUDENTS_FILE.exists() else []

def save_students(s):
    _ensure(); STUDENTS_FILE.write_text(json.dumps(s, indent=2))

def add_student(name, level):
    students = load_students()
    s = {"id": _ts(), "name": name, "level": level, "scores": [], "mastery": {}}
    students.append(s); save_students(students); return s

def add_score(sid, test_name, score, topic, date):
    students = load_students()
    for s in students:
        if s["id"] == sid:
            s["scores"].append({"id": _ts(), "testName": test_name,
                                 "score": score, "topic": topic, "date": date})
            break
    save_students(students)

def set_mastery(sid, topic, level):
    students = load_students()
    for s in students:
        if s["id"] == sid:
            s["mastery"][topic] = level; break
    save_students(students)


# ── Page images ───────────────────────────────────────────────────────────────

def save_page_image(paper_title: str, page: int, img_bytes: bytes):
    _ensure()
    (IMAGES_DIR / f"{_slug(paper_title)}_p{page}.png").write_bytes(img_bytes)

def load_page_image(paper_title: str, page: int) -> bytes | None:
    _ensure()
    p = IMAGES_DIR / f"{_slug(paper_title)}_p{page}.png"
    return p.read_bytes() if p.exists() else None


# ── Question Bank ─────────────────────────────────────────────────────────────

def load_qbank():
    _ensure()
    return json.loads(QBANK_FILE.read_text()) if QBANK_FILE.exists() else []

def save_qbank(q):
    _ensure(); QBANK_FILE.write_text(json.dumps(q, indent=2))

def add_questions(questions, paper_title, stream="", subject="", level=""):
    qbank = load_qbank()
    for q in questions:
        q["id"]         = _ts() + len(qbank)
        q["paperTitle"] = paper_title
        q["stream"]     = stream
        q["subject"]    = subject
        q["level"]      = level
        q["addedAt"]    = datetime.now().isoformat()
        qbank.append(q)
    save_qbank(qbank)


# ── Practice Papers ───────────────────────────────────────────────────────────

def load_papers():
    _ensure()
    return json.loads(PAPERS_FILE.read_text()) if PAPERS_FILE.exists() else []

def save_papers(papers):
    _ensure(); PAPERS_FILE.write_text(json.dumps(papers, indent=2))

def create_paper(title, question_ids):
    papers = load_papers()
    paper = {"id": _ts(), "title": title, "createdAt": datetime.now().isoformat(), "questionIds": question_ids}
    papers.append(paper); save_papers(papers); return paper

def delete_paper(pid):
    save_papers([p for p in load_papers() if p["id"] != pid])


# ── Backup / Restore ──────────────────────────────────────────────────────────

def export_backup() -> bytes:
    return json.dumps({"version": "1.2", "exported": datetime.now().isoformat(),
                        "students": load_students(), "qbank": load_qbank()}, indent=2).encode()

def import_backup(raw: bytes):
    data = json.loads(raw)
    if "students" in data: save_students(data["students"])
    if "qbank"    in data: save_qbank(data["qbank"])

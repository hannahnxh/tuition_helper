"""
YAYTuition — Singapore MOE Secondary Math Tuition Dashboard
Run with: streamlit run app.py
"""

import re
import streamlit as st
from collections import defaultdict
from datetime import date
import storage
import claude_api
import pdf_render
import paper_export
from topics import TOPICS, ALL_TOPICS, SYLLABUS, FORMULA_SHEET

st.set_page_config(
    page_title="YAYTuition",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #f8f9fc; color: #1e293b; }
[data-testid="stSidebar"] { background: #ffffff !important; border-right: 1px solid #e2e8f0; }
[data-testid="stSidebar"] * { color: #475569 !important; }
[data-testid="stSidebarCollapseButton"] { display: none !important; }
.mt-card {
    background: #fff; border: 1px solid #e2e8f0; border-radius: 12px;
    padding: 18px 20px; margin-bottom: 12px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
.score-row { display:flex; justify-content:space-between; align-items:center; padding:9px 0; border-bottom:1px solid #f1f5f9; }
.topic-chip { display:inline-block; background:#eff6ff; color:#2563eb; border-radius:4px; padding:2px 9px; font-size:11px; margin-right:5px; font-weight:500; }
.mastery-wrap { margin-bottom:8px; }
.mastery-label { display:flex; justify-content:space-between; font-size:12px; margin-bottom:3px; }
.mastery-track { height:5px; background:#f1f5f9; border-radius:3px; }
.mastery-fill { height:5px; border-radius:3px; }
.cat-label { font-size:10px; font-weight:700; text-transform:uppercase; letter-spacing:0.5px; color:#94a3b8; margin:14px 0 5px; }
.q-number { display:inline-block; background:#6366f1; color:#fff; border-radius:6px; padding:2px 8px; font-size:12px; font-weight:700; }
.q-number-sm { display:inline-block; background:#f1f5f9; color:#64748b; border-radius:6px; padding:2px 8px; font-size:11px; font-weight:600; }
.section-divider { display:flex; align-items:center; gap:10px; margin:18px 0 10px; font-size:11px; font-weight:700; color:#94a3b8; text-transform:uppercase; letter-spacing:0.5px; }
.section-divider hr { flex:1; border:none; border-top:1px solid #e2e8f0; }
.avatar { border-radius:50%; display:inline-flex; align-items:center; justify-content:center; font-weight:800; color:#fff; flex-shrink:0; }
[data-testid="stMetric"] { background:#fff; border:1px solid #e2e8f0; border-radius:10px; padding:12px 16px; }
[data-testid="stExpander"] { border:1px solid #e2e8f0 !important; border-radius:8px !important; }
.syl-tag { display:inline-block; background:#f1f5f9; color:#64748b; border-radius:4px; padding:2px 8px; font-size:11px; margin:2px 3px 2px 0; }
.tip-box { background:#fffbeb; border:1px solid #fcd34d; border-radius:8px; padding:10px 14px; font-size:13px; color:#92400e; margin-top:8px; }
.mistake-box { background:#fef2f2; border:1px solid #fca5a5; border-radius:8px; padding:10px 14px; font-size:13px; color:#991b1b; margin-top:8px; }
.lo-box { background:#f0fdf4; border:1px solid #86efac; border-radius:8px; padding:10px 14px; font-size:13px; color:#166534; margin-top:8px; }
.formula-row { display:flex; align-items:baseline; gap:12px; padding:7px 0; border-bottom:1px solid #f1f5f9; font-size:13px; }
.formula-name { color:#64748b; min-width:200px; flex-shrink:0; }
.formula-val { color:#1e293b; font-weight:600; font-family:'Courier New',monospace; }
.q-row { display:flex; gap:14px; align-items:flex-start; padding:14px 0; border-bottom:1px solid #f1f5f9; }
.q-meta { font-size:11px; color:#94a3b8; margin-top:4px; }
.sol-box { background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; padding:10px 14px; font-size:12px; color:#475569; line-height:1.8; margin-top:8px; }
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Helpers ──────────────────────────────────────────────────────────────────

MASTERY_LABELS = ["Not set", "Weak", "Basic", "Developing", "Proficient", "Mastered"]
MASTERY_COLORS = ["#e2e8f0", "#fca5a5", "#fcd34d", "#a5b4fc", "#6ee7b7", "#059669"]
AVATAR_GRADS = [
    "linear-gradient(135deg,#6366f1,#a78bfa)",
    "linear-gradient(135deg,#06b6d4,#3b82f6)",
    "linear-gradient(135deg,#10b981,#3b82f6)",
    "linear-gradient(135deg,#f59e0b,#ef4444)",
    "linear-gradient(135deg,#ec4899,#8b5cf6)",
]

def grade_info(scores):
    if not scores: return None, "–", "#94a3b8"
    avg = round(sum(s["score"] for s in scores) / len(scores))
    if avg >= 75:   return avg, "A", "#059669"
    elif avg >= 60: return avg, "B", "#2563eb"
    elif avg >= 50: return avg, "C", "#d97706"
    elif avg >= 45: return avg, "D", "#ea580c"
    else:           return avg, "F", "#dc2626"

def mastery_bar(topic, level):
    color = MASTERY_COLORS[level]; label = MASTERY_LABELS[level]; pct = (level/5)*100
    tc = "#059669" if level == 5 else "#475569"
    return f'<div class="mastery-wrap"><div class="mastery-label"><span style="color:#475569">{topic}</span><span style="color:{tc};font-weight:600;font-size:11px">{label}</span></div><div class="mastery-track"><div class="mastery-fill" style="width:{pct}%;background:{color}"></div></div></div>'

def avatar(name, size=44, idx=0):
    g = AVATAR_GRADS[idx % len(AVATAR_GRADS)]
    return f'<div class="avatar" style="width:{size}px;height:{size}px;background:{g};font-size:{size//2}px">{name[0].upper()}</div>'

def _base_num(num):
    """Extract the leading integer from a question number like '4ii' or '4(a)' → '4'."""
    m = re.match(r'^(\d+)', str(num))
    return m.group(1) if m else str(num)

def topic_chips(topic):
    """Render one or more comma-separated topics as HTML chips."""
    if not topic:
        return ""
    parts = [t.strip() for t in str(topic).split(",") if t.strip()]
    return "".join(f'<span class="topic-chip">{t}</span>' for t in parts)

def _group_questions(questions):
    """Group a list of questions by (paperTitle, base question number), preserving order."""
    groups = defaultdict(list)
    seen_keys = []
    for q in questions:
        key = (q.get("paperTitle", ""), _base_num(q.get("number", "0")))
        if key not in groups:
            seen_keys.append(key)
        groups[key].append(q)
    return [(k, groups[k]) for k in seen_keys]

def _expand_to_full_questions(question_ids, full_qbank):
    """Expand a list of selected question IDs to include all sibling parts of each parent question."""
    by_id = {q["id"]: q for q in full_qbank}
    selected_qs = [by_id[qid] for qid in question_ids if qid in by_id]
    if not selected_qs:
        return list(question_ids)
    bases = {(q.get("paperTitle", ""), _base_num(q.get("number", "0"))) for q in selected_qs}
    return [q["id"] for q in full_qbank if (q.get("paperTitle", ""), _base_num(q.get("number", "0"))) in bases]

# ── Sidebar ───────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown('<div style="padding:4px 0 18px"><div style="font-size:20px;font-weight:800;color:#1e293b">YAYTuition</div><div style="font-size:11px;color:#94a3b8;margin-top:2px">SG Tuition Dashboard</div></div>', unsafe_allow_html=True)
    page = st.radio("Nav", ["Students", "Syllabus", "Paper Analyser", "Question Bank", "Practice Papers", "Settings"], label_visibility="collapsed", key="sidebar_page")
    st.markdown("---")
    st.download_button("Export Backup", data=storage.export_backup(),
        file_name=f"yaytuition-backup-{date.today()}.json", mime="application/json", use_container_width=True)
    st.markdown('<div style="color:#94a3b8;font-size:10px;text-align:center;margin-top:4px">Save to Google Drive</div>', unsafe_allow_html=True)

# Clear student selection when navigating away from Students page
if "Students" not in page:
    st.session_state.pop("selected_student_id", None)

if "api_key" not in st.session_state:
    from pathlib import Path
    kf = Path(__file__).parent / "data" / ".apikey"
    st.session_state.api_key = kf.read_text().strip() if kf.exists() else ""

# ═══════════════════════════════════════════════════════════════════════════════
# STUDENTS
# ═══════════════════════════════════════════════════════════════════════════════

if "Students" in page:
    students = storage.load_students()

    if st.session_state.get("selected_student_id"):
        sid = st.session_state.selected_student_id
        student = next((s for s in students if s["id"] == sid), None)
        if student is None:
            st.session_state.selected_student_id = None; st.rerun()

        if st.button("← Back to Students"):
            st.session_state.selected_student_id = None; st.rerun()

        avg, g, gc = grade_info(student["scores"])
        idx = next((i for i, s in enumerate(students) if s["id"] == sid), 0)

        ca, cb = st.columns([1, 7])
        with ca: st.markdown(avatar(student["name"], 60, idx), unsafe_allow_html=True)
        with cb:
            st.markdown(f"<h2 style='margin:0;color:#1e293b'>{student['name']}</h2><div style='color:#94a3b8;font-size:13px'>{student['level']} · MOE Secondary Math</div>", unsafe_allow_html=True)
            if avg: st.markdown(f"<span style='font-size:26px;font-weight:800;color:{gc}'>{avg}% ({g})</span>", unsafe_allow_html=True)

        st.markdown("")
        c1, c2 = st.columns(2)

        with c1:
            st.markdown("### Test Scores")
            with st.form("score_form"):
                tn = st.text_input("Test name", placeholder="e.g. CA1 2025")
                x1, x2 = st.columns(2)
                sv = x1.number_input("Score (%)", 0, 100, step=1)
                sd = x2.date_input("Date", value=date.today())
                tp = st.multiselect("Topics", ALL_TOPICS)
                if st.form_submit_button("Add Score", use_container_width=True):
                    if tn:
                        storage.add_score(sid, tn, int(sv), tp, str(sd)); st.success("Saved!"); st.rerun()
            st.markdown("")
            if not student["scores"]:
                st.markdown('<div style="color:#94a3b8;font-size:13px;padding:10px 0">No tests yet.</div>', unsafe_allow_html=True)
            else:
                for sc in reversed(student["scores"]):
                    s = sc["score"]
                    c = "#059669" if s>=75 else "#2563eb" if s>=60 else "#d97706" if s>=50 else "#dc2626"
                    raw_topics = sc.get("topic", "")
                    topics_str = ", ".join(raw_topics) if isinstance(raw_topics, list) else raw_topics
                    st.markdown(f'<div class="score-row"><div><div style="font-size:13px;font-weight:600;color:#1e293b">{sc["testName"]}</div><div style="font-size:11px;color:#94a3b8">{topics_str} · {sc["date"]}</div></div><div style="font-size:22px;font-weight:800;color:{c}">{s}%</div></div>', unsafe_allow_html=True)

        with c2:
            st.markdown("### Topic Mastery")
            edit_mode = st.toggle("Edit mastery")
            for cat, topics in TOPICS.items():
                st.markdown(f'<div class="cat-label">{cat}</div>', unsafe_allow_html=True)
                for topic in topics:
                    lv = student["mastery"].get(topic, 0)
                    if edit_mode:
                        new_lv = st.select_slider(topic, options=[0,1,2,3,4,5], value=lv, format_func=lambda x: MASTERY_LABELS[x])
                        if new_lv != lv: storage.set_mastery(sid, topic, new_lv); st.rerun()
                    else:
                        st.markdown(mastery_bar(topic, lv), unsafe_allow_html=True)
    else:
        st.markdown("## Students")
        st.markdown(f'<div style="color:#94a3b8;font-size:13px;margin-bottom:18px">{len(students)} enrolled</div>', unsafe_allow_html=True)

        with st.expander("Add New Student"):
            with st.form("add_form"):
                x1, x2 = st.columns([3,1])
                nm = x1.text_input("Name", placeholder="Student's full name")
                lv = x2.selectbox("Level", ["Sec 1","Sec 2","Sec 3","Sec 4","Sec 5"])
                if st.form_submit_button("Add Student", use_container_width=True):
                    if nm.strip(): storage.add_student(nm.strip(), lv); st.success(f"Added {nm}!"); st.rerun()

        if not students:
            st.markdown('<div style="text-align:center;padding:50px 0;color:#94a3b8"><div style="font-size:48px">👨‍🎓</div><div style="font-size:15px;font-weight:600;color:#475569;margin-top:10px">No students yet</div></div>', unsafe_allow_html=True)
        else:
            cols = st.columns(3)
            for i, s in enumerate(students):
                avg, g, gc = grade_info(s["scores"])
                with cols[i % 3]:
                    st.markdown(f'<div class="mt-card"><div style="display:flex;align-items:center;gap:12px">{avatar(s["name"],44,i)}<div style="flex:1;min-width:0"><div style="color:#1e293b;font-weight:700;font-size:15px">{s["name"]}</div><div style="color:#94a3b8;font-size:12px;margin-top:2px">{s["level"]} · {len(s["scores"])} tests</div></div><div style="text-align:right;flex-shrink:0"><div style="color:{gc};font-weight:800;font-size:24px">{g}</div>{"<div style='color:#94a3b8;font-size:11px'>"+str(avg)+"%</div>" if avg else ""}</div></div></div>', unsafe_allow_html=True)
                    if st.button("Open profile →", key=f"op_{s['id']}", use_container_width=True):
                        st.session_state.selected_student_id = s["id"]; st.rerun()

# ═══════════════════════════════════════════════════════════════════════════════
# SYLLABUS — 3 dropdowns: Stream / Subject / Level
# ═══════════════════════════════════════════════════════════════════════════════

elif "Syllabus" in page:
    st.markdown("## MOE Mathematics Syllabus")
    st.markdown('<p style="color:#64748b;font-size:13px;margin-bottom:20px">Singapore O-Level Mathematics · Learning outcomes, key concepts, common mistakes & exam tips.</p>', unsafe_allow_html=True)

    tab_syl, tab_formulas = st.tabs(["Syllabus by Level", "Formula Sheet"])

    with tab_syl:
        # 3 side-by-side dropdowns
        d1, d2, d3 = st.columns(3)

        streams = list(SYLLABUS.keys())  # G2, G3
        stream = d1.selectbox("Stream", streams, format_func=lambda x: "Normal (Academic)" if x == "G2" else "Express")

        subjects = list(SYLLABUS[stream].keys())
        subject = d2.selectbox("Subject", subjects)

        levels = list(SYLLABUS[stream][subject].keys())
        level = d3.selectbox("Level", levels)

        st.markdown("")
        level_data = SYLLABUS[stream][subject][level]  # dict of strand → list of topic blocks

        all_cats = list(level_data.keys())
        sel_cat = st.selectbox("Filter by strand", ["All strands"] + all_cats)
        cats_to_show = all_cats if sel_cat == "All strands" else [sel_cat]

        for cat in cats_to_show:
            topic_blocks = level_data.get(cat, [])
            if not topic_blocks: continue
            st.markdown(f'<div class="section-divider"><span>{cat}</span><hr/><span style="background:#eff6ff;color:#2563eb;border-radius:12px;padding:2px 10px;font-size:12px">{len(topic_blocks)} topics</span></div>', unsafe_allow_html=True)

            for block in topic_blocks:
                with st.expander(f"**{block.get('title', '')}**"):
                    cc1, cc2 = st.columns(2)
                    with cc1:
                        st.markdown("**Learning Outcomes**")
                        los = "".join(f"<div style='margin-bottom:4px'>✓ {lo}</div>" for lo in block.get("outcomes", []))
                        st.markdown(f'<div class="lo-box">{los}</div>', unsafe_allow_html=True)
                        st.markdown("<br>**Key Concepts**", unsafe_allow_html=True)
                        for kc in block.get("concepts", []):
                            st.markdown(f'<span class="syl-tag">{kc}</span>', unsafe_allow_html=True)
                    with cc2:
                        st.markdown("**Common Mistakes**")
                        ms = "".join(f"<div style='margin-bottom:4px'>✗ {m}</div>" for m in block.get("mistakes", []))
                        st.markdown(f'<div class="mistake-box">{ms}</div>', unsafe_allow_html=True)
                        st.markdown("<br>**Exam Tips**", unsafe_allow_html=True)
                        st.markdown(f'<div class="tip-box"> {block.get("tips", "")}</div>', unsafe_allow_html=True)

    with tab_formulas:
        st.markdown('<p style="color:#64748b;font-size:13px;margin-bottom:16px">Essential O-Level Mathematics formulas.</p>', unsafe_allow_html=True)
        for section, formulas in FORMULA_SHEET.items():
            st.markdown(f'<div class="section-divider"><span>{section}</span><hr/></div>', unsafe_allow_html=True)
            st.markdown('<div class="mt-card">', unsafe_allow_html=True)
            for name, formula in formulas:
                st.markdown(f'<div class="formula-row"><span class="formula-name">{name}</span><span class="formula-val">{formula}</span></div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        txt = "YAYTuition — MOE O-LEVEL MATHEMATICS FORMULA SHEET\n" + "="*52 + "\n\n"
        for section, formulas in FORMULA_SHEET.items():
            txt += f"\n{section.upper()}\n" + "-"*len(section) + "\n"
            for name, val in formulas:
                txt += f"  {name:<35} {val}\n"
        st.download_button("Download Formula Sheet (.txt)", data=txt, file_name="moe_math_formulas.txt", mime="text/plain")

# ═══════════════════════════════════════════════════════════════════════════════
# PAPER ANALYSER
# ═══════════════════════════════════════════════════════════════════════════════

elif "Paper Analyser" in page:
    st.markdown("## Paper Analyser")
    st.markdown('<p style="color:#64748b;font-size:13px;margin-bottom:20px">Upload a scanned exam PDF or image — Claude AI extracts every question, solution and MOE topic tag automatically.</p>', unsafe_allow_html=True)

    if not st.session_state.api_key:
        st.warning("No API key set. Go to **Settings** and add your Anthropic API key.")
    else:
        # Paper metadata — 3 dropdowns
        pm1, pm2, pm3 = st.columns(3)
        pa_stream  = pm1.selectbox("Stream",  ["G3 (Express)", "G2 (Normal Academic)"], key="pa_stream")
        pa_subject = pm2.selectbox("Subject", ["Mathematics", "Additional Mathematics"], key="pa_subject")
        pa_level   = pm3.selectbox("Level",   ["Sec 1", "Sec 2", "Sec 3", "Sec 4", "Sec 5"],   key="pa_level")

        uploaded = st.file_uploader("Choose exam paper", type=["pdf","png","jpg","jpeg","webp"])
        if uploaded:
            ext = uploaded.name.rsplit(".",1)[-1].lower()
            mime = {"pdf":"application/pdf","png":"image/png","jpg":"image/jpeg","jpeg":"image/jpeg","webp":"image/webp"}.get(ext,"image/jpeg")
            st.markdown(f'<div style="color:#64748b;font-size:13px;margin-bottom:10px">📎 <strong>{uploaded.name}</strong></div>', unsafe_allow_html=True)
            if st.button("Analyse Paper", type="primary"):
                with st.spinner("Claude is reading your paper… (30–60s for long papers)"):
                    try:
                        file_bytes = uploaded.read()
                        result = claude_api.analyse_paper(file_bytes, mime, st.session_state.api_key)
                        paper_title = result.get("paperTitle","Untitled")

                        # Render & save pages that have figures
                        if mime == "application/pdf":
                            fig_pages = {q.get("page",1) for q in result.get("questions",[]) if q.get("hasFigure")}
                            if fig_pages:
                                try:
                                    pages = pdf_render.pdf_to_page_images(file_bytes)
                                    for pg in fig_pages:
                                        idx = pg - 1
                                        if 0 <= idx < len(pages):
                                            storage.save_page_image(paper_title, pg, pdf_render.pil_to_bytes(pages[idx]))
                                except Exception as re:
                                    st.warning(f"Could not render figures: {re}")
                        elif mime.startswith("image/"):
                            # Single image — save as page 1 if any question has a figure
                            if any(q.get("hasFigure") for q in result.get("questions",[])):
                                storage.save_page_image(paper_title, 1, file_bytes)

                        storage.add_questions(
                            result.get("questions",[]),
                            paper_title,
                            stream=pa_stream, subject=pa_subject, level=pa_level
                        )
                        st.session_state["last_result"] = result
                        st.session_state["last_meta"] = {"stream": pa_stream, "subject": pa_subject, "level": pa_level}
                        st.success(f"✓ Extracted **{len(result.get('questions',[]))} questions** from **{paper_title}** — saved to Question Bank")
                    except Exception as e:
                        st.error(f"Error: {e}")

        if "last_result" in st.session_state:
            result = st.session_state["last_result"]
            meta = st.session_state.get("last_meta", {})
            st.markdown(f"### {result.get('paperTitle','Paper')}")
            meta_line = "  ·  ".join(filter(None, [meta.get("stream",""), meta.get("subject",""), meta.get("level","")]))
            st.markdown(f'<div style="color:#94a3b8;font-size:12px;margin-bottom:16px">{len(result.get("questions",[]))} questions · {meta_line}</div>', unsafe_allow_html=True)

            for q in result.get("questions", []):
                cn, cb = st.columns([1, 11])
                with cn:
                    st.markdown(f'<span class="q-number">Q{q.get("number","?")}</span>', unsafe_allow_html=True)
                with cb:
                    st.markdown(f'<div style="color:#1e293b;font-size:13px;line-height:1.7;margin-bottom:6px">{q.get("questionText","")}</div>', unsafe_allow_html=True)
                    if q.get("hasFigure"):
                        img_bytes = storage.load_page_image(result.get("paperTitle",""), q.get("page",1))
                        if img_bytes:
                            st.image(img_bytes, use_container_width=True)
                    chips = f'<span class="topic-chip">{q.get("topic","")}</span>'
                    if q.get("marks"): chips += f'<span style="background:#f8fafc;border:1px solid #e2e8f0;color:#64748b;border-radius:4px;padding:2px 8px;font-size:11px">{q["marks"]} marks</span>'
                    st.markdown(chips, unsafe_allow_html=True)
                    if q.get("solutionText"):
                        st.markdown(f'<div class="sol-box">{q["solutionText"]}</div>', unsafe_allow_html=True)
                st.markdown('<hr style="border-color:#f1f5f9;margin:10px 0">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# QUESTION BANK
# ═══════════════════════════════════════════════════════════════════════════════

elif "Question Bank" in page:
    qbank = storage.load_qbank()
    st.markdown("## Question Bank")
    st.markdown(f'<div style="color:#94a3b8;font-size:13px;margin-bottom:16px">{len(qbank)} questions · {len({q.get("paperTitle","") for q in qbank})} papers</div>', unsafe_allow_html=True)

    if not qbank:
        st.markdown('<div style="text-align:center;padding:50px 0;color:#94a3b8"><div style="font-size:48px"></div><div style="font-size:15px;font-weight:600;color:#475569;margin-top:10px">No questions yet</div><div style="font-size:13px;margin-top:4px">Upload papers in the Paper Analyser</div></div>', unsafe_allow_html=True)
    else:
        # Row 1: 3 metadata dropdowns
        qb1, qb2, qb3 = st.columns(3)
        all_streams  = ["All streams"]  + sorted({q.get("stream","")  for q in qbank if q.get("stream")})
        all_subjects = ["All subjects"] + sorted({q.get("subject","") for q in qbank if q.get("subject")})
        all_levels   = ["All levels"]   + sorted({q.get("level","")   for q in qbank if q.get("level")})
        qb_stream  = qb1.selectbox("Stream",  all_streams,  key="qb_stream")
        qb_subject = qb2.selectbox("Subject", all_subjects, key="qb_subject")
        qb_level   = qb3.selectbox("Level",   all_levels,   key="qb_level")

        # Row 2: search + topic filter
        f1, f2 = st.columns([3,2])
        search = f1.text_input("Search", placeholder="Keyword or paper name…")
        tf = f2.selectbox("Filter by topic", ["All topics"] + ALL_TOPICS)

        filtered = [
            q for q in qbank
            if (qb_stream  == "All streams"  or q.get("stream")  == qb_stream)
            and (qb_subject == "All subjects" or q.get("subject") == qb_subject)
            and (qb_level   == "All levels"   or q.get("level")   == qb_level)
            and (tf == "All topics" or q.get("topic") == tf)
            and (not search or search.lower() in q.get("questionText","").lower() or search.lower() in q.get("paperTitle","").lower())
        ]

        if not filtered:
            st.info("No questions match your filter.")
        else:
            grouped = {}
            for q in filtered: grouped.setdefault(q.get("topic","Other"),[]).append(q)

            for topic in ALL_TOPICS:
                qs = grouped.get(topic)
                if not qs: continue
                cat = next((c for c, ts in TOPICS.items() if topic in ts), "")
                st.markdown(f'<div class="section-divider"><span style="color:#94a3b8">{cat}</span><hr/><span style="color:#1e293b;font-size:14px;font-weight:700">{topic}</span><span style="background:#eff6ff;color:#2563eb;border-radius:12px;padding:2px 10px;font-size:12px">{len(qs)}</span></div>', unsafe_allow_html=True)

                for q in qs:
                    cn, cb = st.columns([1, 11])
                    with cn:
                        st.markdown(f'<span class="q-number-sm">Q{q.get("number","?")}</span>', unsafe_allow_html=True)
                    with cb:
                        st.markdown(f'<div style="color:#1e293b;font-size:13px;line-height:1.7;margin-bottom:4px">{q.get("questionText","")}</div>', unsafe_allow_html=True)
                        if q.get("hasFigure"):
                            img_bytes = storage.load_page_image(q.get("paperTitle",""), q.get("page",1))
                            if img_bytes:
                                st.image(img_bytes, use_container_width=True)
                        # paper · stream · subject · level · marks
                        badge_parts = [q.get("paperTitle","")]
                        tag = "  ·  ".join(filter(None, [q.get("stream",""), q.get("subject",""), q.get("level","")]))
                        if tag: badge_parts.append(tag)
                        if q.get("marks"): badge_parts.append(f'{q["marks"]} marks')
                        meta = f'<span style="color:#94a3b8;font-size:11px">{"  ·  ".join(badge_parts)}</span>'
                        st.markdown(meta, unsafe_allow_html=True)
                        if q.get("solutionText"):
                            st.markdown(f'<div class="sol-box">{q["solutionText"]}</div>', unsafe_allow_html=True)
                    st.markdown('<hr style="border-color:#f1f5f9;margin:8px 0">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PRACTICE PAPERS
# ═══════════════════════════════════════════════════════════════════════════════

elif "Practice Papers" in page:
    qbank = storage.load_qbank()
    papers = storage.load_papers()
    qbank_by_id = {q["id"]: q for q in qbank}

    tab_create, tab_saved = st.tabs(["Create Paper", "Saved Papers"])

    with tab_create:
        st.markdown("### Build a Practice Paper")
        st.markdown('<p style="color:#64748b;font-size:13px;margin-bottom:16px">Filter questions from your Question Bank, select the ones you want, then save as a practice paper.</p>', unsafe_allow_html=True)

        # Persistent selection set — survives filter changes (unlike widget keys which
        # Streamlit clears when a widget is not rendered in the current run).
        if "pp_selected_ids" not in st.session_state:
            st.session_state["pp_selected_ids"] = set()
        _sel: set = st.session_state["pp_selected_ids"]

        # Deferred checkbox clear after saving a paper
        if st.session_state.pop("pp_do_clear", False):
            _sel.clear()

        if not qbank:
            st.markdown('<div style="text-align:center;padding:40px 0;color:#94a3b8"><div style="font-size:13px">No questions yet — upload papers in the Paper Analyser first.</div></div>', unsafe_allow_html=True)
        else:
            # Filters
            f1, f2, f3, f4 = st.columns([2, 2, 2, 2])
            all_streams  = ["All"] + sorted({q.get("stream","")  for q in qbank if q.get("stream")})
            all_subjects = ["All"] + sorted({q.get("subject","") for q in qbank if q.get("subject")})
            all_levels   = ["All"] + sorted({q.get("level","")   for q in qbank if q.get("level")})
            pf_stream  = f1.selectbox("Stream",  all_streams,           key="pf_stream")
            pf_subject = f2.selectbox("Subject", all_subjects,          key="pf_subject")
            pf_level   = f3.selectbox("Level",   all_levels,            key="pf_level")
            pf_topic   = f4.selectbox("Topic",   ["All"] + ALL_TOPICS,  key="pf_topic")

            filtered_q = [
                q for q in qbank
                if (pf_stream  == "All" or q.get("stream")  == pf_stream)
                and (pf_subject == "All" or q.get("subject") == pf_subject)
                and (pf_level   == "All" or q.get("level")   == pf_level)
                and (pf_topic   == "All" or q.get("topic")   == pf_topic)
            ]

            st.markdown(f'<div style="color:#94a3b8;font-size:12px;margin:8px 0 12px">{len(filtered_q)} questions match your filters</div>', unsafe_allow_html=True)

            ca, cb = st.columns([1, 1])
            if ca.button("Select all visible", use_container_width=True):
                for q in filtered_q:
                    _sel.add(q["id"])
                st.rerun()
            if cb.button("Clear selection", use_container_width=True):
                _sel.clear()
                st.rerun()

            st.markdown("")
            # Group by paper + base question number so parts stay together
            for (paper_name, base), group_qs in _group_questions(filtered_q):
                all_in_group = all(q["id"] in _sel for q in group_qs)

                gh_cb, gh_label = st.columns([1, 11])
                grp_check = gh_cb.checkbox("", value=all_in_group, key=f"pp_g_{paper_name}_{base}", label_visibility="hidden")
                if grp_check != all_in_group:
                    for q in group_qs:
                        if grp_check:
                            _sel.add(q["id"])
                        else:
                            _sel.discard(q["id"])
                    st.rerun()
                gh_label.markdown(f'<div style="font-size:11px;color:#94a3b8;padding-top:6px">{paper_name} · Q{base}</div>', unsafe_allow_html=True)

                for q in group_qs:
                    qid = q["id"]
                    pad, col_cb, col_body = st.columns([1, 1, 10])
                    # Pre-seed the widget value from the persistent set on every render,
                    # so it survives filter changes even when the widget wasn't rendered.
                    st.session_state[f"pp_q_{qid}"] = qid in _sel

                    def _on_q_change(qid=qid):
                        if st.session_state.get(f"pp_q_{qid}"):
                            st.session_state["pp_selected_ids"].add(qid)
                        else:
                            st.session_state["pp_selected_ids"].discard(qid)

                    col_cb.checkbox("", key=f"pp_q_{qid}", on_change=_on_q_change, label_visibility="hidden")
                    with col_body:
                        marks_badge = f'<span style="background:#f8fafc;border:1px solid #e2e8f0;color:#64748b;border-radius:4px;padding:2px 8px;font-size:11px">{q["marks"]} marks</span>' if q.get("marks") else ""
                        st.markdown(
                            f'<div style="color:#1e293b;font-size:13px;line-height:1.6;margin-bottom:3px">'
                            f'<strong style="color:#6366f1">Q{q.get("number","")}</strong>  {q.get("questionText","")}'
                            f'</div>{topic_chips(q.get("topic",""))}{marks_badge}',
                            unsafe_allow_html=True
                        )
                        if q.get("hasFigure"):
                            img_bytes = storage.load_page_image(q.get("paperTitle",""), q.get("page", 1))
                            if img_bytes:
                                st.image(img_bytes, use_container_width=True)
                st.markdown('<hr style="border-color:#f1f5f9;margin:8px 0">', unsafe_allow_html=True)

            selected_ids = list(_sel)
            n_sel = len(selected_ids)

            st.markdown("---")
            st.markdown(f'<div style="font-size:13px;color:#475569;margin-bottom:8px"><strong>{n_sel}</strong> question{"s" if n_sel != 1 else ""} selected</div>', unsafe_allow_html=True)
            with st.form("save_paper_form"):
                paper_title = st.text_input("Paper title", placeholder="e.g. Sec 3 Algebra Practice 1")
                if st.form_submit_button("Save Practice Paper", type="primary", use_container_width=True):
                    if not paper_title.strip():
                        st.error("Please enter a title.")
                    elif n_sel == 0:
                        st.error("Select at least one question.")
                    else:
                        storage.create_paper(paper_title.strip(), selected_ids)
                        st.session_state["pp_do_clear"] = True
                        st.session_state["_pp_toast"] = f'"{paper_title.strip()}" saved with {n_sel} question{"s" if n_sel != 1 else ""}!'
                        st.rerun()

            # Toast shown at bottom of create tab, right after the save form
            if "_pp_toast" in st.session_state:
                st.toast(st.session_state.pop("_pp_toast"), icon="✅")

    with tab_saved:
        st.markdown("### Saved Practice Papers")
        papers = storage.load_papers()
        if not papers:
            st.markdown('<div style="text-align:center;padding:40px 0;color:#94a3b8"><div style="font-size:13px">No practice papers yet — create one in the Build tab.</div></div>', unsafe_allow_html=True)
        else:
            for paper in reversed(papers):
                expanded_ids = _expand_to_full_questions(paper["questionIds"], qbank)
                qs = [qbank_by_id[qid] for qid in expanded_ids if qid in qbank_by_id]
                total_marks = sum(q.get("marks", 0) or 0 for q in qs)
                created = paper["createdAt"][:10]
                with st.expander(f"**{paper['title']}** · {len(qs)} questions{' · ' + str(total_marks) + ' marks' if total_marks else ''} · {created}"):
                    dl_col, del_col = st.columns([3, 1])
                    pdf_key = f"pdf_{paper['id']}"
                    with dl_col:
                        if pdf_key not in st.session_state:
                            if st.button("Generate", key=f"gen_{paper['id']}", use_container_width=True):
                                with st.spinner("Building…"):
                                    st.session_state[pdf_key] = paper_export.build_practice_html(
                                        paper["title"], _group_questions(qs), storage.load_page_image
                                    )
                        # Check again — may have just been generated above
                        if pdf_key in st.session_state:
                            st.download_button(
                                "Download (open → Save as PDF)",
                                data=st.session_state[pdf_key],
                                file_name=f"{paper['title'].replace(' ', '_')}.html",
                                mime="text/html",
                                key=f"dl_{paper['id']}",
                                use_container_width=True,
                            )
                    with del_col:
                        if st.button("Delete", key=f"del_{paper['id']}", use_container_width=True):
                            storage.delete_paper(paper["id"])
                            st.session_state.pop(pdf_key, None)
                            st.rerun()

                    st.markdown("")
                    seen_figs: set = set()
                    for (_, base), group_qs in _group_questions(qs):
                        for q in group_qs:
                            cn, cb = st.columns([1, 11])
                            with cn:
                                st.markdown(f'<span class="q-number">Q{q.get("number","")}</span>', unsafe_allow_html=True)
                            with cb:
                                marks_badge = f'<span style="background:#f8fafc;border:1px solid #e2e8f0;color:#64748b;border-radius:4px;padding:2px 8px;font-size:11px;margin-left:6px">{q["marks"]} marks</span>' if q.get("marks") else ""
                                st.markdown(
                                    f'<div style="color:#1e293b;font-size:13px;line-height:1.7;margin-bottom:4px">{q.get("questionText","")}</div>'
                                    f'{topic_chips(q.get("topic",""))}{marks_badge}',
                                    unsafe_allow_html=True
                                )
                                if q.get("hasFigure"):
                                    fig_key = (q.get("paperTitle", ""), q.get("page", 1))
                                    if fig_key not in seen_figs:
                                        img_bytes = storage.load_page_image(q.get("paperTitle",""), q.get("page", 1))
                                        if img_bytes:
                                            st.image(img_bytes, use_container_width=True)
                                        seen_figs.add(fig_key)
                        st.markdown('<hr style="border-color:#f1f5f9;margin:8px 0">', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# SETTINGS
# ═══════════════════════════════════════════════════════════════════════════════

elif "Settings" in page:
    st.markdown("## Settings")
    st.markdown("### Anthropic API Key")
    st.markdown('<div style="color:#64748b;font-size:12px;margin-bottom:10px">Required for Paper Analyser. Get a key at <a href="https://console.anthropic.com" target="_blank" style="color:#2563eb">console.anthropic.com</a>. Stored in your local <code>data/</code> folder.</div>', unsafe_allow_html=True)
    with st.form("key_form"):
        ki = st.text_input("API Key", value=st.session_state.api_key, type="password", placeholder="sk-ant-…")
        if st.form_submit_button("Save API Key", type="primary"):
            st.session_state.api_key = ki.strip()
            from pathlib import Path
            kf = Path(__file__).parent / "data" / ".apikey"
            kf.parent.mkdir(exist_ok=True); kf.write_text(ki.strip())
            st.success("API key saved!")

    st.markdown("---")
    st.markdown("### Import Backup")
    bf = st.file_uploader("Choose backup JSON", type=["json"])
    if bf:
        if st.button("Restore Backup", type="primary"):
            try: storage.import_backup(bf.read()); st.success("Backup restored!")
            except Exception as e: st.error(f"Import failed: {e}")

    st.markdown("---")
    st.markdown("### ℹAbout")
    st.markdown('<div style="color:#64748b;font-size:12px;line-height:2"><div><strong style="color:#475569">Version:</strong> 1.2 · Singapore MOE Secondary Mathematics</div><div><strong style="color:#475569">Storage:</strong> JSON files in <code>data/</code> folder</div><div><strong style="color:#475569">Backup:</strong> Export Backup in sidebar → save to Google Drive</div><div><strong style="color:#475569">AI:</strong> Claude Haiku (vision) for Paper Analyser</div></div>', unsafe_allow_html=True)

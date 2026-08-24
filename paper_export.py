"""
Generate a print-ready HTML file for a practice paper.
Figures are embedded as base64 data URIs.
Open the HTML in any browser and use File → Print → Save as PDF.
"""

import base64
import io
from datetime import date


def _b64_img(img_bytes: bytes) -> str:
    b64 = base64.b64encode(img_bytes).decode()
    return f"data:image/png;base64,{b64}"


def _topic_chips_html(topic: str) -> str:
    if not topic:
        return ""
    parts = [t.strip() for t in str(topic).split(",") if t.strip()]
    return "".join(f'<span class="chip topic-chip">{t}</span>' for t in parts)


def build_practice_html(title: str, grouped_questions: list, load_image_fn) -> bytes:
    """
    grouped_questions: list of ((paper_title, base_num), [question, ...])
    load_image_fn: callable(paper_title, page) -> bytes | None
    Returns UTF-8 encoded HTML bytes.
    """
    total_qs    = sum(len(qs) for _, qs in grouped_questions)
    total_marks = sum(q.get("marks", 0) or 0 for _, qs in grouped_questions for q in qs)
    meta_parts  = [f"{total_qs} question{'s' if total_qs != 1 else ''}"]
    if total_marks:
        meta_parts.append(f"{total_marks} marks")
    meta_str = "  ·  ".join(meta_parts) + f"  ·  {date.today()}"

    # ── Build question HTML ───────────────────────────────────────────────────
    body_parts: list[str] = []
    seen_figures: set = set()  # tracks (paper_title, page) pairs already embedded
    for (paper_name, _base), group_qs in grouped_questions:
        group_html: list[str] = []
        for q in group_qs:
            num    = q.get("number", "")
            marks  = q.get("marks")
            q_text = q.get("questionText", "")
            topic  = q.get("topic", "")

            chips_html = _topic_chips_html(topic)
            if marks:
                chips_html += f'<span class="chip marks-chip">{marks} mark{"s" if marks != 1 else ""}</span>'

            fig_html = ""
            if q.get("hasFigure"):
                fig_key = (q.get("paperTitle", ""), q.get("page", 1))
                if fig_key not in seen_figures:
                    img_bytes = load_image_fn(q.get("paperTitle", ""), q.get("page", 1))
                    if img_bytes:
                        fig_html = f'<div class="figure"><img src="{_b64_img(img_bytes)}" alt="figure"></div>'
                    seen_figures.add(fig_key)

            group_html.append(f"""
        <div class="question">
          <span class="q-badge">Q{num}</span>
          <div class="q-body">
            <div class="q-text">{q_text}</div>
            {fig_html}
            <div class="chips">{chips_html}</div>
          </div>
        </div>""")

        paper_label = f'<div class="paper-label">{paper_name}</div>' if paper_name else ""
        body_parts.append(f"""
      <div class="question-group">
        {paper_label}
        {"".join(group_html)}
      </div>
      <hr class="group-divider">""")

    questions_html = "\n".join(body_parts)

    # ── Full HTML document ────────────────────────────────────────────────────
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;0,9..40,800;1,9..40,400&display=swap" rel="stylesheet">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      font-family: 'DM Sans', system-ui, -apple-system, sans-serif;
      background: #f8f9fc;
      color: #1e293b;
      font-size: 13px;
      line-height: 1.6;
    }}

    .page {{
      max-width: 860px;
      margin: 0 auto;
      background: #fff;
      min-height: 100vh;
      padding: 48px 56px 60px;
      box-shadow: 0 0 0 1px #e2e8f0;
    }}

    /* ── Header ── */
    .header {{ margin-bottom: 20px; }}
    .paper-title {{
      font-size: 26px;
      font-weight: 800;
      color: #1e293b;
      line-height: 1.2;
      margin-bottom: 6px;
    }}
    .paper-meta {{ font-size: 12px; color: #94a3b8; font-weight: 500; }}
    .title-rule {{
      border: none;
      border-top: 2px solid #1e293b;
      margin: 14px 0 20px;
    }}

    /* ── Print bar (hidden when printing) ── */
    .print-bar {{
      display: flex;
      justify-content: flex-end;
      margin-bottom: 28px;
    }}
    .print-btn {{
      background: #6366f1;
      color: #fff;
      border: none;
      border-radius: 8px;
      padding: 9px 20px;
      font-family: inherit;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      letter-spacing: 0.01em;
    }}
    .print-btn:hover {{ background: #4f46e5; }}

    /* ── Question groups ── */
    .question-group {{ margin-bottom: 4px; }}
    .paper-label {{
      font-size: 11px;
      color: #94a3b8;
      font-style: italic;
      margin-bottom: 6px;
      font-weight: 500;
    }}
    .group-divider {{
      border: none;
      border-top: 1px solid #e2e8f0;
      margin: 4px 0 20px;
    }}

    /* ── Individual question ── */
    .question {{
      display: flex;
      gap: 14px;
      align-items: flex-start;
      padding: 14px 0;
      border-bottom: 1px solid #f1f5f9;
    }}
    .q-badge {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: #6366f1;
      color: #fff;
      border-radius: 7px;
      padding: 3px 10px;
      font-size: 12px;
      font-weight: 700;
      white-space: nowrap;
      flex-shrink: 0;
      margin-top: 1px;
      letter-spacing: 0.01em;
    }}
    .q-body {{ flex: 1; min-width: 0; }}
    .q-text {{
      font-size: 13px;
      line-height: 1.75;
      color: #1e293b;
      margin-bottom: 8px;
    }}
    .figure {{ margin: 8px 0 10px; }}
    .figure img {{
      max-width: 100%;
      border-radius: 6px;
      border: 1px solid #e2e8f0;
    }}
    .chips {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: 2px; }}
    .chip {{
      display: inline-block;
      border-radius: 4px;
      padding: 2px 9px;
      font-size: 11px;
      font-weight: 500;
    }}
    .topic-chip {{ background: #eff6ff; color: #2563eb; }}
    .marks-chip {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      color: #64748b;
      font-weight: 400;
    }}

    /* ── Footer ── */
    .footer {{
      margin-top: 48px;
      font-size: 11px;
      color: #cbd5e1;
      text-align: center;
    }}

    /* ── Print styles ── */
    @media print {{
      body {{ background: #fff; }}
      .page {{ box-shadow: none; padding: 0; max-width: 100%; }}
      .print-bar {{ display: none; }}
      .question-group {{ break-inside: avoid; }}
      .question {{ break-inside: avoid; }}
      .q-badge {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
      .topic-chip {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
      .figure img {{ max-width: 85%; }}
    }}
  </style>
</head>
<body>
  <div class="page">

    <div class="print-bar">
      <button class="print-btn" onclick="window.print()">Save as PDF</button>
    </div>

    <div class="header">
      <h1 class="paper-title">{title}</h1>
      <div class="paper-meta">{meta_str}</div>
    </div>
    <hr class="title-rule">

    {questions_html}

    <div class="footer">Generated by YAYTuition</div>
  </div>
</body>
</html>"""

    return html.encode("utf-8")


# Keep old name as alias so existing callers that use build_practice_pdf still work
def build_practice_pdf(title: str, grouped_questions: list, load_image_fn) -> bytes:
    return build_practice_html(title, grouped_questions, load_image_fn)

"""
MathTrack — Claude API integration
Analyses exam papers and extracts questions with solutions.
"""

import anthropic
import base64
import json
import re

_TOPIC_ALIASES = {
    "Numbers": "Numbers & Their Operations",
    "Ratio": "Ratio & Proportion",
    "Percentage": "Percentage",
    "Rate": "Rate & Speed",
    "AlgExpr": "Algebraic Expressions & Formulae",
    "Functions": "Functions & Graphs",
    "Equations": "Equations & Inequalities",
    "Sets": "Set Language & Notation",
    "Matrices": "Matrices",
    "QuadFns": "Quadratic Functions",
    "Surds": "Surds",
    "Polynomials": "Polynomials & Partial Fractions",
    "Binomial": "Binomial Expansions",
    "ExpLog": "Exponential & Logarithmic Functions",
    "Sequences": "Sequences & Series",
    "Angles": "Angles, Triangles & Polygons",
    "Congruence": "Congruence & Similarity",
    "Pythagoras": "Pythagoras Theorem & Trigonometry",
    "Mensuration": "Mensuration",
    "Circles": "Properties of Circles",
    "CoordGeom": "Coordinate Geometry",
    "Vectors": "Vectors In 2 Dimensions",
    "TrigFns": "Trigonometric Functions, Identities And Equations",
    "CircleGeom": "Coordinate Geometry In 2 Dimensions",
    "PlaneGeomProofs": "Proofs in Plane Geometry",
    "DataAnalysis": "Data Handling & Analysis",
    "Probability": "Probability",
    "Calculus": "Differentiation & Integration",
}

_TOPIC_SHORT = ", ".join(_TOPIC_ALIASES.keys())


def _salvage_json(raw: str) -> dict:
    """Extract all complete question objects from a truncated JSON response."""
    title_m = re.search(r'"paperTitle"\s*:\s*"((?:[^"\\]|\\.)*)"', raw)
    title = title_m.group(1) if title_m else "Unknown Paper"

    questions = []
    for m in re.finditer(r'\{[^{}]*\}', raw):
        candidate = m.group()
        if '"number"' in candidate:
            try:
                q = json.loads(candidate)
                if "number" in q:
                    questions.append(q)
            except json.JSONDecodeError:
                pass

    return {"paperTitle": title, "questions": questions}


def analyse_paper(file_bytes: bytes, media_type: str, api_key: str) -> dict:
    client = anthropic.Anthropic(api_key=api_key)

    b64 = base64.standard_b64encode(file_bytes).decode("utf-8")

    if media_type == "application/pdf":
        content_block = {
            "type": "document",
            "source": {"type": "base64", "media_type": "application/pdf", "data": b64},
        }
    else:
        content_block = {
            "type": "image",
            "source": {"type": "base64", "media_type": media_type, "data": b64},
        }

    prompt = f"""You are analysing a Singapore MOE Secondary Mathematics exam paper.

Extract every question and sub-part. Return ONLY valid JSON, no markdown fences, no extra text.

JSON format:
{{
  "paperTitle": "descriptive title with school/year/level e.g. SJI Sec 2 EOY 2024 Paper 1",
  "questions": [
    {{
      "number": "1a",
      "topic": "AlgExpr",
      "marks": 2,
      "page": 1,
      "hasFigure": false,
      "questionText": "Full question text written out completely, including all given information and what is being asked.",
      "solutionText": "Complete worked solution with all steps shown. If no solution/answer key is present on the paper, write null."
    }}
  ]
}}

topic must be one of: {_TOPIC_SHORT}
marks: integer extracted from [2] or (2 marks) notation, or null if not shown
page: 1-indexed page number where the question appears
hasFigure: true if the question references or requires a diagram, graph, figure, or table shown on the page — false otherwise
questionText: write out the full question exactly as it appears, including all parts
solutionText: full worked solution if an answer key/solutions are present on the paper, otherwise null

Extract every numbered question and lettered sub-part separately."""

    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=8096,
        messages=[
            {
                "role": "user",
                "content": [
                    content_block,
                    {"type": "text", "text": prompt},
                ],
            }
        ],
    )

    raw = message.content[0].text.strip()

    # Strip markdown fences if present
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        # Response may have been truncated — salvage all complete question objects
        data = _salvage_json(raw)
        if not data["questions"]:
            raise ValueError(f"Could not parse JSON from Claude response: {raw[:300]}")

    # Expand topic aliases
    for q in data.get("questions", []):
        short = q.get("topic", "")
        q["topic"] = _TOPIC_ALIASES.get(short, short)

    return data

"""
PDF page rendering using pdftoppm.
"""
import subprocess
import tempfile
import os
from pathlib import Path
from PIL import Image
import io


def pdf_to_page_images(pdf_bytes: bytes, dpi: int = 150) -> list[Image.Image]:
    """Convert PDF bytes → list of PIL Images (one per page)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        pdf_path = os.path.join(tmpdir, "paper.pdf")
        out_prefix = os.path.join(tmpdir, "page")
        with open(pdf_path, "wb") as f:
            f.write(pdf_bytes)
        subprocess.run(
            ["pdftoppm", "-r", str(dpi), "-png", pdf_path, out_prefix],
            capture_output=True, check=True
        )
        pages = []
        for fname in sorted(Path(tmpdir).glob("page-*.png")):
            pages.append(Image.open(fname).copy())
        return pages


def pil_to_bytes(img: Image.Image, format: str = "PNG") -> bytes:
    buf = io.BytesIO()
    img.save(buf, format=format)
    return buf.getvalue()

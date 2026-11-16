"""Build the Overleaf upload: copy every figure that main.tex includes from the final run into
paper/figures/, run basic LaTeX sanity checks, and zip main.tex + references.bib + figures/.

From the repository root:  python paper/make_overleaf_zip.py [--figures figures/final_20261116] [--out paper/Overleaf_Source.zip]
Then on Overleaf: New Project -> Upload Project -> choose the zip -> Recompile (pdfLaTeX, BibTeX run automatically).
"""
from __future__ import annotations

import argparse
import re
import shutil
import zipfile
from pathlib import Path

PAPER = Path(__file__).resolve().parent


def latex_checks(tex: str, bib: str) -> list[str]:
    """Cheap static checks (no compiler here): braces, environments, labels/refs, citations."""
    problems = []
    body = re.sub(r"(?<!\\)%.*", "", tex)                          # strip comments
    if body.count("{") - body.count("\\{") != body.count("}") - body.count("\\}"):
        problems.append(f"unbalanced braces: {body.count('{')} '{{' vs {body.count('}')} '}}'")
    for env in set(re.findall(r"\\begin\{(\w+\*?)\}", body)):
        b, e = body.count(f"\\begin{{{env}}}"), body.count(f"\\end{{{env}}}")
        if b != e:
            problems.append(f"environment {env}: {b} begin vs {e} end")
    labels = set(re.findall(r"\\label\{([^}]+)\}", body))
    for ref in set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", body)):
        if ref not in labels:
            problems.append(f"\\ref to undefined label {ref}")
    keys = set(re.findall(r"@\w+\{([^,]+),", bib))
    for group in re.findall(r"\\cite\{([^}]+)\}", body):
        for k in group.split(","):
            if k.strip() not in keys:
                problems.append(f"\\cite of unknown key {k.strip()}")
    if "\\TBD{" in body.replace("\\newcommand{\\TBD}", ""):
        problems.append(f"{body.count('TBD{') - 1} \\TBD placeholders left")
    return problems


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--figures", default="figures/final_20261116")
    ap.add_argument("--out", default=str(PAPER / "Overleaf_Source.zip"))
    a = ap.parse_args()
    tex = (PAPER / "main.tex").read_text(encoding="utf-8")
    bib = (PAPER / "references.bib").read_text(encoding="utf-8")
    src, dst = Path(a.figures), PAPER / "figures"
    dst.mkdir(exist_ok=True)
    used = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", re.sub(r"(?<!\\)%.*", "", tex))
    for name in used:
        f = src / name
        if not f.exists():
            raise SystemExit(f"figure {name} not found in {src}")
        shutil.copy2(f, dst / name)
    problems = latex_checks(tex, bib)
    print(f"{len(used)} figures copied to {dst}")
    print("LaTeX checks: " + ("OK" if not problems else "\n  " + "\n  ".join(problems)))
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(PAPER / "main.tex", "main.tex")
        z.write(PAPER / "references.bib", "references.bib")
        for name in used:
            z.write(dst / name, f"figures/{name}")
    print(f"wrote {a.out} ({Path(a.out).stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()

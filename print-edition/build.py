# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdf==7.4.0"]
# ///
"""Build and validate the collected Letter edition from the book and its two companion notes."""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BOOK = ROOT / "output/tensor-geometry-for-humans/tensor-geometry-for-humans.tex"
DEST = ROOT / "output/pdf/tensor-geometry-for-humans-collected.pdf"

# Local page numbers in each original, independent of the pagination of the book.
# The order matches companions.tex. Fail loudly if a source changes length.
NOTES = {
    "corner": ("output/pdf/what-can-one-corner-see.tex", 2, {
        1: "The triangle", 2: "From matrices to primes",
    }),
    "board": ("marking-a-board.tex", 10, {
        1: "The board and its local rule", 3: "Grids and the lower bound",
        6: "Constructing the sheets", 9: "Errors and sources",
    }),
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def edit(source, old, new):
    check(source.count(old) == 1, f"Expected one occurrence of {old!r}. Check the print edits.")
    return source.replace(old, new)


def compile_tex(work, name, source, passes=1):
    (work / f"{name}.tex").write_text(source, encoding="utf-8")
    engine = ["pdftex", "-ini"] if passes == 1 else ["pdflatex"]
    for n in range(passes):
        print(f"{name} ({n + 1}/{passes})", flush=True)
        result = subprocess.run(
            engine + ["-halt-on-error", "-interaction=nonstopmode", f"{name}.tex"],
            cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        if result.returncode:
            raise RuntimeError(result.stdout.decode(errors="replace")[-1800:])
    log = (work / f"{name}.log").read_text(errors="replace")
    errors = [line for line in log.splitlines() if re.search(
        r"Overfull|Missing character|undefined|multiply defined|destination with the same|"
        r"Rerun to get|Rerun to ensure|has been referenced but does not exist", line)]
    check(not errors, f"{name} layout or reference problems: {errors}")
    return PdfReader(work / f"{name}.pdf")


def note_source(name, path):
    # Apply print-edition adjustments to the upstream A4 note in the scratch copy only.
    text = (ROOT / path).read_text(encoding="utf-8")
    if name == "board":
        # These A4 figures print at 720/842 of their original size. Enlarge
        # the legends locally in each figure, leaving the footers alone.
        font = r"\font\caption=cmss10 at 10pt"
        text = edit(text, font, font + "\n" + r"\font\figurecaption=cmss10 at 11pt")
        text = edit(text, r"\spaceskip=0.001pt\ignorespaces #2",
                    r"\let\caption=\figurecaption\spaceskip=0.001pt\ignorespaces #2")
        text = edit(text, r"For a first reading follow pages 1, 2, 4, 5 with $d=2$, then pages 6--8. ", "")
        text = edit(text, r"The companion program board\_checks.py checks the small examples and the finite transformations. It cannot test an asymptotic exponent.",
                    "The smallest test is the four-cell board on page 2. It illustrates the local rule. The exponent concerns growing boards.")
        # Otherwise plain TeX consumes the L in Laszlo as part of "1fill".
        text = edit(text, "plus 1fil #2", r"plus 1fil\relax #2")
        # A white border keeps the rectangle visible across dark squares.
        text = edit(text, ".8 .24 .05 RG 2.1 w 1 63 40 40 re S",
                    "1 G 4.6 w 1 63 40 40 re S .59 .18 .05 RG 2.1 w 1 63 40 40 re S")
    return text


def layout(name):
    # Height and bottom edge in PDF points on 612 x 792 Letter paper.
    return (738, 40) if name == "corner" else (720, 58)


def prepare_notes(work):
    docs = {}
    for name, (path, count, sections) in NOTES.items():
        doc = compile_tex(work, name, note_source(name, path), 2 if name == "corner" else 1)
        check(len(doc.pages) == count, f"Review section boundaries for {name}")
        check(all(1 <= i <= count for i in sections), f"Invalid page in {name}")
        docs[name] = doc
        height, base = layout(name)
        pages = []
        for i in range(1, count + 1):
            if name == "board" and i == count:
                pages.append(r"\addtocontents{toc}{\protect\companionkey}")
            pages.append(rf"\facsimile{{{name}}}{{{i}}}{{{height}}}{{{base}}}{{{sections.get(i, '')}}}")
        (work / f"{name}-pages.tex").write_text("\n".join(pages), encoding="utf-8")
    return docs


def book_source():
    text = BOOK.read_text(encoding="utf-8")
    text = edit(text, r"\begin{document}", "\\input{front}\n\\begin{document}")
    text = edit(text, r"\tableofcontents",
                "\\pdfbookmark[0]{Contents}{volume-contents}\n\\tableofcontents")
    text = edit(text, "pdftitle={Tensor Geometry for Humans:", "pdftitle={Tensor Geometry for Humans (Collected Edition):")
    text = edit(text, r"\normalsize\scshape\color{ink}December 2026",
                r"\normalsize\scshape\color{ink}Collected edition\enspace"
                r"{\color{rust}\textbullet}\enspace December 2026")
    return edit(text, "% BACK COVER", "\\input{companions}\n% BACK COVER")


def page_map(pdf):
    return {key: pdf.get_destination_page_number(dest)
            for key, dest in pdf.named_destinations.items()}


def restore_links(pdf, notes, target):
    # TeX's includegraphics retains vectors and searchable text but drops link
    # annotations. Restore each one and resolve local p1, p2, ... in its own PDF.
    destinations = page_map(pdf)
    writer = PdfWriter(clone_from=pdf)
    writer.pdf_header = pdf.pdf_header
    writer.set_page_label(0, 0, prefix="Cover")
    writer.set_page_label(1, 1, prefix="Credits")
    for name, doc in notes.items():
        height, base = layout(name)
        local = page_map(doc)
        for i, p in enumerate(doc.pages, 1):
            dest = destinations[f"leaf.{name}.{i}"]
            scale = height / float(p.mediabox.height)
            left = (612 - scale * float(p.mediabox.width)) / 2
            for ref in p.get("/Annots", []):
                a = ref.get_object()
                action = a["/A"]
                rect = tuple(float(x) * scale + offset for x, offset in
                             zip(a["/Rect"], (left, base, left, base)))
                if action["/S"] == "/URI":
                    link = Link(rect=rect, url=action["/URI"])
                else:
                    check(action["/S"] == "/GoTo", f"Unexpected action in {name}")
                    number = local[action["/D"]] + 1
                    link = Link(rect=rect, target_page_index=destinations[f"leaf.{name}.{number}"])
                writer.add_annotation(dest, link)
    writer.write(target)


def validate(path, work, notes):
    pdf = PdfReader(path)
    pages = page_map(pdf)
    labels = pdf.page_labels
    start = pages["volume-contents.0"]
    end = pages["companions"] + 1
    check(end - start == 3, "Review the layout of the contents pages")
    guide = pages["appendix-guide.1"]
    check(guide == end - 1, "Appendix guide must open on the last contents page")
    guide_links = [a.get_object()["/A"].get("/D") for a in pdf.pages[guide].get("/Annots", [])]
    for letter in "ABCDEF":
        # The guide links both the purpose and the page number. The detailed
        # contents below it provide one additional link for each of E and F.
        minimum = 2 if letter in "ABCD" else 3
        check(guide_links.count(f"appendix.{letter}") >= minimum, f"Missing guide link for {letter}")
    check(labels[pages["chapter.1"]] == "1", "Unexpected main text numbering")
    end_notes = pages["leaf.board.10"] + 1
    for i, page in enumerate(pdf.pages[:end_notes]):
        content = page.extract_text().strip()
        check(content, f"Blank interior page {i+1}")
        check(not re.search(r"\.(?:html|py)\b|in the lab\b|companion program|README\.md", content, re.I),
              f"Digital instructions on print page {i+1}")
    links = 0
    targets = set()
    for i, page in enumerate(pdf.pages):
        check(tuple(page.mediabox) == (0, 0, 612, 792), f"Non-Letter page {i+1}")
        for ref in page.get("/Annots", []):
            annot = ref.get_object()
            links += 1
            if "/Dest" in annot:
                check(annot["/Dest"][0].get_object().get("/Type") == "/Page", "Missing target")
            elif annot["/A"]["/S"] == "/GoTo":
                target = annot["/A"]["/D"]
                check(target in pages and pages[target] >= 0, f"Broken link to {target}")
                if start <= i < end:
                    targets.add(target)
            else:
                url = annot["/A"]["/URI"]
                check(re.match(r"^https?://[^\s\\]+$", url), f"Malformed URL: {url}")
    toc = (work / "collected.toc").read_text()
    entries = re.findall(r"^\\contentsline .*?\{([ivx]+|[0-9]+)\}\{([^{}]+)\}%", toc, re.M)
    check(entries and len(entries) == toc.count(r"\contentsline"), "Could not parse the complete contents")
    for label, dest in entries:
        check(dest in targets and labels[pages[dest]] == label, f"Contents mismatch: {dest} / {label}")
    for letter, (name, note) in zip("EF", notes.items(), strict=True):
        divider = pages["appendix." + letter]
        for i in range(len(note.pages)):
            index = pages[f"leaf.{name}.{i+1}"]
            check(index == divider + 1 + i, f"Page order in {letter}")
            check(len(pdf.pages[index].get("/Annots", [])) == 2 + len(note.pages[i].get("/Annots", [])),
                  f"Link count on {letter} page {i+1}")
        print(f"Appendix {letter}: p. {labels[divider]}, PDF page {divider+1}")
    check(len(pdf.pages) % 2 == 0 and len(pdf.pages) - end_notes in (1, 2),
          "Back cover must face out on the last sheet")
    if end_notes % 2 == 0:
        check(not pdf.pages[-2].extract_text().strip(), "Inside back cover must be blank")
    check(labels[-1] == "Back cover" and pdf.pages[-1].extract_text().strip(),
          "Missing back cover or page label")
    print(f"{len(pdf.pages)} Letter pages, {len(entries)} contents entries, {links} links")


def main():
    with tempfile.TemporaryDirectory(prefix="tensor-geometry-for-humans-") as tmp:
        work = Path(tmp)
        for name in ("front.tex", "companions.tex"):
            shutil.copyfile(HERE / name, work / name)
        notes = prepare_notes(work)
        book = compile_tex(work, "collected", book_source(), 3)
        result = work / DEST.name
        restore_links(book, notes, result)
        validate(result, work, notes)
        shutil.copyfile(result, DEST)
        print(DEST)


if __name__ == "__main__":
    main()

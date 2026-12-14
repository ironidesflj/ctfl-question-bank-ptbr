"""Append study mappings only after verifying LO codes in supplied ISTQB PDFs."""
import json
import re
import sys
from pathlib import Path
from verify_axon_ids import EXAMS, ROOT, verify

SOURCES = {
    "ctfl": ("4.0.1", "https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf"),
    "ctal-ta": ("4.0", "https://istqb.org/?sdm_process_download=1&download_id=5745"),
    "ctal-tm": ("3.0", "https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTAL-TM_Syllabus_v3.0_zKjKsaN.pdf"),
    "ct-ai": ("2.0", "https://istqb.org/wp-content/uploads/2026/05/ISTQB-_CTAI_Syllabus_v2.0_Release.pdf"),
    "ctal-at": ("2.0", "https://istqb.org/?sdm_process_download=1&download_id=9324"),
}


def extend(questions, directory):
    pending = {}
    for slug, (cert, _, prefix) in EXAMS.items():
        ids = ROOT / f"axon/{slug}-public-ids.json"
        refs = ROOT / f"axon/{slug}-reference-candidates.json"
        identity = dict(exam=slug, lang="pt-BR")
        if ids.exists() != refs.exists():
            raise ValueError(f"Incomplete ledger: {slug}")
        ledger = json.loads(ids.read_text()) if ids.exists() else dict(identity, lastIssued=0, mappings=[])
        review = json.loads(refs.read_text()) if refs.exists() else dict(identity, records=[])
        known = {m["internalId"] for m in ledger["mappings"]}
        additions = [q for q in questions if q["cert"] == cert and q["pool"] == "study"
                     and q["id"] not in known and not q.get("retired")]
        if not additions:
            continue
        from pypdf import PdfReader
        pdf = PdfReader(str(directory / f"{slug}.pdf"))
        text = re.sub(r"\s", "", "".join(p.extract_text() for p in pdf.pages))
        version, url = SOURCES[slug]
        for q in sorted(additions, key=lambda q: q["id"]):
            if not q.get("lo") or q["lo"] + "(K" not in text:
                raise ValueError(f'{q["id"]}: LO absent from syllabus')
            ledger["lastIssued"] += 1
            mapping = dict(internalId=q["id"], publicId=f'{prefix}{ledger["lastIssued"]:05d}')
            ledger["mappings"].append(mapping)
            review["records"].append(dict(
                **mapping, state="candidate", confidence="média", reference=url,
                referenceTitle=f'ISTQB {cert} v{version} — LO {q["lo"]}',
                reviewNote="LO do banco localizado no syllabus oficial por extração de texto."
            ))
        pending[ids], pending[refs] = ledger, review
    for path, data in pending.items():
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    verify()


if __name__ == "__main__":
    extend(json.loads((ROOT / "synapse-question-bank.json").read_text())["questions"], Path(sys.argv[1]))

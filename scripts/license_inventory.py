"""Report declared license metadata for installed distributions; not a legal determination."""
from importlib.metadata import distributions

def clean(value):
    return " ".join(str(value).split())

print("Installed dependency license inventory (including environment tools)")
print("Name\tVersion\tLicense declaration / classifiers\tLicense files")
for dist in sorted(distributions(), key=lambda d: (d.metadata.get("Name") or "").lower()):
    meta = dist.metadata
    name = meta.get("Name", "UNKNOWN")
    license_text = meta.get("License-Expression") or meta.get("License") or ""
    classifiers = [c for c in meta.get_all("Classifier", []) if c.startswith("License ::")]
    found = [str(f) for f in (dist.files or []) if "/licenses/" in str(f).lower() or str(f).lower().endswith(("license", "license.txt", "license.md", "copying", "notice", "notice.txt"))]
    declaration = clean(license_text)[:350] or "; ".join(classifiers) or "UNKNOWN: manual review required"
    print(f"{name}\t{dist.version}\t{declaration}\t{len(found)}")
print("Do not treat metadata or absence of warnings as third-party legal clearance. Inspect accompanying license files and bundled components before redistribution.")

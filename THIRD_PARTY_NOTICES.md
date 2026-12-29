# Third-party notices and dependency review

Review date: 29 December 2026.

This repository contains the project's own source and generated assets plus references to external libraries. Dependencies are installed separately via requirements.txt; this does not transfer their copyright to Mahmud Ibrahim.

## Principal dependencies

Library | Upstream license information (not exact wheel clearance) | Source
--- | --- | ---
streamlit | Apache-2.0 | https://github.com/streamlit/streamlit/blob/develop/lib/pyproject.toml
pandas | BSD-3-Clause | https://github.com/pandas-dev/pandas/blob/main/LICENSE
fastapi | MIT | https://github.com/fastapi/fastapi/blob/master/LICENSE
uvicorn | See upstream license text; resolve exact installed version | https://github.com/encode/uvicorn/blob/main/LICENSE.md

Python standard library components remain governed by their applicable license. GitHub Actions checkout/setup-python and the GitHub/Streamlit hosting services are external services and retain their own terms.

## Declared requirements

```text
streamlit>=1.40,<2
pandas>=2.2,<3
fastapi>=0.115,<1
uvicorn>=0.30,<1
```

All declared, transitive and bundled package license terms must be reviewed for the actual resolved versions/platform before distribution of binaries, containers, or commercial use. Some wheels include components under additional licenses. Retain all required notices. Run `python scripts/license_inventory.py` in the installed environment to list metadata, then inspect the corresponding license files; UNKNOWN or ambiguous declarations are not approved automatically. This report does not certify third-party compliance. See [source and asset record](SOURCE_PROVENANCE.md).

Hosted application: [data handling notice](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html) · [Streamlit provider privacy notice](https://streamlit.io/privacy-policy).

## Reproducible CI inventory — 29 December 2026

The installed-package metadata is recorded in [DEPENDENCY_LICENSES.tsv](DEPENDENCY_LICENSES.tsv) (CI job 162173070432; 43 distributions, including CI tooling). Installation and `pip check` passed. This is a point-in-time environment inventory, not a rights clearance. In particular certifi declares MPL-2.0; retain its applicable notices and review file-level source obligations if distributing modified covered files or bundled artifacts. Streamlit declares Apache-2.0, but the simple filename scan detected zero license files in the installed distribution; consult upstream license and notices before redistributing. NumPy, pandas and other binary wheels may carry additional bundled terms. Do not publish a container or copied dependency bundle without checking these terms and preserving all required notices. No project license is changed by this inventory.

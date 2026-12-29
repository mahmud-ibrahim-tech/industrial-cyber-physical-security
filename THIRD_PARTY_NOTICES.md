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

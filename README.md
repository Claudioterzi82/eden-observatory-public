# EDEN — Humanity & AI Observatory
**Concept and vision: Claudio Terzi · Public edition 0.5 · 8 December 2026**

[Public site — Italiano / English / Français / Español](https://claudioterzi82.github.io/eden-observatory-public/)

An independent civic observatory: technology should expand real human freedom, not replace one master with another.

- [Interactive public edition](docs/index.html)
- [Historical Italian public copy](docs/original/index.html)
- [Evidence registry](docs/original/registro_fonti.json)
- [Governance and threat model](GOVERNANCE.md)

The multilingual edition is a new presentation of the project, not an exact line-by-line translation. The historical Italian v0.3 interface is preserved in docs/original; the historical v0.2 public copy replaces one personal-conversation hyperlink with the public Claude artifact. Byte-identical originals and ZIP remain in a private archive and are deliberately not redistributed.

## Run locally
Open docs/index.html. Works offline except for external source links and fetching the public audit. For a local HTTP preview: python -m http.server 8000 --directory docs.

## Automated source monitoring
Python 3.10+, standard library only. Run python integrity/audit_public.py --online to verify the release manifest and check approved public sources. Output: docs/audit/latest.json. It never rewrites the evidence registry, scores, forecasts or rules. A weekly GitHub Actions workflow is provided; verify activation and successful runs in the Actions tab. Availability checks do not validate scientific claims.

## Independence
The manifest detects changed files relative to the retained manifest. A malicious administrator could replace both; external checkpoints, independent signatures, transparent funding and independent reviewers remain necessary. No claim of absolute incorruptibility. Public access is not an open-source licence.

© 2026 Claudio Terzi. All rights reserved. AI-assisted development; Claude's contribution attributed. No validated prediction or constituted institution.

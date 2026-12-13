"""Verify compiled Arabic coverage against the three release POT files, offline.

Run python scripts/check_v16_release.py /path/to/frappe-bench/apps
or pass the folder containing frappe-main.pot, erpnext-main.pot and hrms-main.pot.
"""

import argparse
import gettext
import hashlib
import io
import json
from pathlib import Path

from babel.messages.mofile import write_mo
from babel.messages.pofile import read_po

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "arabic_translations" / "locale"


def compiled(path):
	with path.open("rb") as stream:
		catalog = read_po(stream, abort_invalid=True)
	data = io.BytesIO()
	write_mo(data, catalog, use_fuzzy=False)
	data.seek(0)
	return gettext.GNUTranslations(data)


def main():
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("templates", type=Path)
	args = parser.parse_args()
	manifest = json.loads((ROOT / "docs/v16-0.6.0.json").read_text(encoding="utf8"))
	overlay = compiled(LOCALE / "ar.po")
	for key, expected in manifest["smoke"].items():
		if overlay.gettext(key) != expected:
			raise SystemExit(f"Unexpected translation for {key!r}")
	for app, target in manifest["apps"].items():
		path = args.templates / app / app / "locale" / "main.pot"
		if not path.exists():
			path = args.templates / f"{app}-main.pot"
		raw = path.read_bytes().replace(b"\r\n", b"\n")
		if hashlib.sha256(raw).hexdigest() != target["sha256"]:
			raise SystemExit(f"{app}: expected the template from {target['version']}")
		template = read_po(io.BytesIO(raw), abort_invalid=True)
		bundle = compiled(LOCALE / "other-apps" / "v16" / app / app / "locale" / "ar.po")
		keys = {f"{m.context}\x04{m.id}" if m.context else m.id for m in template if m.id.strip()}
		for name, mo in (("overlay", overlay), ("bundle", bundle)):
			missing = sorted(key for key in keys if not mo._catalog.get(key, "").strip())
			if missing:
				raise SystemExit(f"{app}/{name}: {len(missing)} missing, including {missing[:5]!r}")
		print(f"{app} {target['version']}: {len(keys)} keys in the compiled overlay and bundle")


if __name__ == "__main__":
	main()

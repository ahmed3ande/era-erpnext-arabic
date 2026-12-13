# CP-07 · Techno Era Arabic 0.6.0

The [release manifest](v16-0.6.0.json) records the SHA-256 hashes of the
templates in [Frappe 16.65.0](https://github.com/frappe/frappe/tree/v16.65.0),
[ERPNext 16.62.0](https://github.com/frappe/erpnext/tree/v16.62.0) and
[HRMS 16.60.3](https://github.com/frappe/hrms/tree/v16.60.3).

Compared with 0.5.1, the combined catalog gains 7,659 keys and changes 1,142
existing values. It preserves all previous keys. This update incorporates
selected contributions from [Ibrahim](https://github.com/ibrahim317/erpnext-arabic-full-translation/commit/c1ad8ae24b65c85ee111b09f6c3132742618f682)
since 7168aaf, along with Egyptian accounting, manufacturing and HR terminology.
The v15 distribution is unchanged.

## Reproduce the coverage check

Run the following in the app repository with Babel and GNU gettext installed.
The first command expects the three tagged repositories in the apps folder.

```sh
python scripts/check_v16_release.py /path/to/frappe-bench/apps
python scripts/check_catalogs.py
python scripts/audit_translations.py --fail-on-placeholder
```

The check compiles the overlay and v16 bundles in memory and verifies 9,850
Frappe, 12,424 ERPNext and 2,229 HRMS keys with their contexts. One ERPNext
key consists of two spaces and is skipped. The catalog also includes labels
from code and fixtures, such as HR document and bank change requests.
Technical terms and product names may intentionally retain their spelling.

## Runtime checks and limitations

Place the overlay after the other apps. A successful deployment report shows
17 matching labels, no apps after Era and the expected version. Check the
customer balance, a journal voucher, material consumption and a bank change
request in Arabic. Custom translations can override catalog values and separate
frontends may use independent loaders.

The banking and recruitment screens both use the context-free keys “Cleared”
and “Posted On”. The combined catalog gives precedence to تمت التسوية and
تاريخ الترحيل for banking. Recruitment may display these until the callers
supply distinct contexts. The HRMS package retains تم الاجتياز and تاريخ النشر.
The audit differences for “In” and “Change” reflect explicit valuation contexts.
Review English-token findings in context before translating identifiers.

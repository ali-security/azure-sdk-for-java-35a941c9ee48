"""Print per-suite results, every skipped test with its reason, and a total
from the surefire XML reports (the console only prints skip counts)."""
import glob
import os
import sys
import xml.etree.ElementTree as ET

files = sorted(glob.glob(os.path.join(sys.argv[1], "TEST-*.xml")))
if not files:
    sys.exit("no surefire reports")
total = fail = err = skip = 0
skipped = []
for f in files:
    root = ET.parse(f).getroot()
    t, fl, er, sk = (int(root.get(k, 0)) for k in ("tests", "failures", "errors", "skipped"))
    print(f"SUITE {root.get('name')} tests={t} failures={fl} errors={er} skipped={sk}")
    total, fail, err, skip = total + t, fail + fl, err + er, skip + sk
    for tc in root.iter("testcase"):
        s = tc.find("skipped")
        if s is not None:
            msg = (s.get("message") or (s.text or "").strip() or "(no message)").splitlines()[0]
            skipped.append(f"  SKIPPED {tc.get('classname')}#{tc.get('name')} -- {msg}")
print("SKIPPED TESTS (class#test -- reason):")
print("\n".join(skipped) if skipped else "  (none)")
print(f"TOTAL tests={total} failures={fail} errors={err} skipped={skip} passed={total - fail - err - skip}")

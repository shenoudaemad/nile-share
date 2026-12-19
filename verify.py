"""Checks for nile-share. Run: python3 verify.py  (exit 0 = all pass)."""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model  # noqa: E402

checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return f.read()


# ---------- files ----------
required = ["index.html", "app.js", "data.js", "model.py", "verify.py",
            "README.md", "LICENSE", "changelog.md"]
missing = [f for f in required if not os.path.exists(os.path.join(HERE, f))]
check("all 8 files present", not missing, "missing: %s" % missing)

html = read("index.html")
app = read("app.js")
readme = read("README.md")
data = model.load()

# ---------- data ----------
pop = data["pop"]
check("66 population rows", len(pop) == 66, "got %d" % len(pop))
check("years 1960-2025 contiguous", [r[0] for r in pop] == list(range(1960, 2026)))
check("population strictly increasing", all(pop[i][1] < pop[i + 1][1] for i in range(len(pop) - 1)))
check("2025 population is 118,365,995", pop[-1][1] == 118365995, str(pop[-1][1]))
check("Nile allocation is 55.5 bcm", abs(data["share_bcm"] - 55.5) < 1e-9, str(data["share_bcm"]))
check("population source is the World Bank", "World Bank" in data["pop_source"] and "SP.POP.TOTL" in data["pop_source"])

s = model.summary(data)
check("2025 share is 469 m3 (460-480)", 460 <= s["share_today"] <= 480, "%.1f" % s["share_today"])
check("1960 share is 2,063 m3 (2000-2100)", 2000 <= s["share_first"] <= 2100, "%.1f" % s["share_first"])
check("litres per day is 1,285 (1250-1320)", 1250 <= s["litres_per_day"] <= 1320, "%.0f" % s["litres_per_day"])
check("crosses 1,000 m3 in 1988", math.floor(s["cross_1000"]) == 1988, "%.2f" % s["cross_1000"])
check("crosses 500 m3 in 2021", math.floor(s["cross_500"]) == 2021, "%.2f" % s["cross_500"])
check("daily figure falls 22 litres over a year (20-24)",
      20 <= s["daily_figure_drop_per_year"] <= 24, "%.1f" % s["daily_figure_drop_per_year"])
check("daily figure falls 0.06 litres per day (0.055-0.065)",
      0.055 <= s["daily_figure_drop_per_day"] <= 0.065, "%.4f" % s["daily_figure_drop_per_day"])
check("population grew 4.4x (4.3-4.5)", 4.3 <= s["pop_ratio"] <= 4.5, "%.2f" % s["pop_ratio"])
check("2050 projection 305-335 m3", 300 <= s["proj_2050_a"] <= 340 and 300 <= s["proj_2050_b"] <= 340,
      "%.0f / %.0f" % (s["proj_2050_a"], s["proj_2050_b"]))

# ---------- page numbers match the model ----------
check("page shows 2,063 m3 for 1960", "2,063" in html)
check("page shows 55.5 billion allocation", "55.5" in html)
check("page shows 4.4x population growth", "4.4" in html)
check("page cites the World Bank data link",
      "data.worldbank.org/indicator/SP.POP.TOTL" in html)

# ---------- page structure ----------
check("page loads data.js and app.js", 'src="data.js"' in html and 'src="app.js"' in html)
ar_blocks = len(re.findall(r'class="[^"]*\bar\b', html))
en_blocks = len(re.findall(r'class="[^"]*\ben\b', html))
check("page is bilingual (>=20 ar and >=20 en blocks)",
      ar_blocks >= 20 and en_blocks >= 20, "%d / %d" % (ar_blocks, en_blocks))
check("page has viewport meta and a title", 'name="viewport"' in html and "<title>" in html)
check("no external script, style or font", not re.search(r'(src|href)="https?://', html.replace(
    "https://data.worldbank.org/indicator/SP.POP.TOTL?locations=EG", "")))
check("app.js makes no network calls", "fetch(" not in app and "XMLHttpRequest" not in app)

ids = set(re.findall(r'getElementById\("([^"]+)"\)', app))
missing_ids = sorted(i for i in ids if 'id="%s"' % i not in html)
check("every id app.js needs exists in the page", not missing_ids, str(missing_ids))

# ---------- wording ----------
check("no safety claim in the page", "آمن" not in html and not re.search(r'\bsafe\b', html, re.I))
check("no claim that the daily figure drops 22 litres every day",
      "بيقل كل يوم" not in html and "drops by about" not in html)
check("page says the allocation is not actual consumption",
      "مش اللي كل واحد بياخده فعلاً" in html and "not what each person actually consumes" in html)
check("page says the thresholds are compared to this proxy",
      "مش قياس مباشر للفقر المائي" in html and "not a direct measurement of scarcity" in html)
check("README says the thresholds are compared to this proxy",
      "مش قياس مباشر للفقر المائي" in readme and "not a direct measurement of scarcity" in readme)
check("projection labelled as a model, not a forecast",
      "إسقاط نموذجي" in html and "not an official forecast" in html)

# ---------- README ----------
check("README has both languages", "# نصيبك من مية النيل" in readme and "# Your share of the Nile" in readme)
check("README states the limits", "حدود لازم تتعرف" in readme and "## Limits" in readme)
check("README carries the live link", "https://shenoudaemad.github.io/nile-share/" in readme)
check("README says how to run it", "python3 -m http.server" in readme)
check("changelog has v1.0.0", "v1.0.0" in read("changelog.md"))
check("license is MIT", "MIT License" in read("LICENSE"))

# ---------- report ----------
failed = [c for c in checks if not c[1]]
for name, ok, detail in checks:
    print(("PASS  " if ok else "FAIL  ") + name + (("  [" + detail + "]") if detail and not ok else ""))
print("\n%d checks, %d passed, %d failed" % (len(checks), len(checks) - len(failed), len(failed)))
sys.exit(1 if failed else 0)

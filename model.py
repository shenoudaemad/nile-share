"""Independent recomputation of every figure on the page, in Python.

Reads data.js (World Bank population series), applies the same arithmetic the
page uses, and prints the results. verify.py imports this module.
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path=None):
    path = path or os.path.join(HERE, "data.js")
    raw = open(path, encoding="utf-8").read()
    body = raw[raw.index("{"): raw.rindex("}") + 1]
    return json.loads(body)


def share_per_person(bcm, pop):
    """m3 per person per year = allocation (bcm) / population."""
    return bcm * 1e9 / pop


def series(data):
    bcm = data["share_bcm"]
    return [(y, p, share_per_person(bcm, p)) for y, p in data["pop"]]


def crossing(rows, threshold):
    """Fractional year in which the share first drops below threshold."""
    for i in range(1, len(rows)):
        y0, _, s0 = rows[i - 1]
        y1, _, s1 = rows[i]
        if s0 > threshold >= s1:
            f = (s0 - threshold) / (s0 - s1)
            return y0 + f
    return None


def growth_rate(rows, span=10):
    """Average annual growth over the last `span` years, log scale."""
    p_end = rows[-1][1]
    p_start = rows[-1 - span][1]
    return math.log(p_end / p_start) / span


def project(rows, bcm, mode="a", end_year=2050, slow_rate=0.010):
    g = growth_rate(rows)
    p = rows[-1][1]
    y_last = rows[-1][0]
    out = []
    for y in range(y_last + 1, end_year + 1):
        f = (y - y_last) / (end_year - y_last)
        r = g if mode == "a" else g + (slow_rate - g) * f
        p *= math.exp(r)
        out.append((y, p, share_per_person(bcm, p)))
    return out


def summary(data):
    rows = series(data)
    bcm = data["share_bcm"]
    g = growth_rate(rows)
    today = rows[-1][2]
    a = project(rows, bcm, "a")
    b = project(rows, bcm, "b")
    return {
        "first_year": rows[0][0],
        "last_year": rows[-1][0],
        "population_last": rows[-1][1],
        "share_first": rows[0][2],
        "share_today": today,
        "litres_per_day": today * 1000 / 365,
        "cross_1000": crossing(rows, 1000),
        "cross_500": crossing(rows, 500),
        "growth": g,
        "litres_per_day": today * 1000 / 365,
        # Drop of the litres-per-day figure over one year of growth, and per day.
        "daily_figure_drop_per_year": today * 1000 / 365 * g,
        "daily_figure_drop_per_day": today * 1000 / 365 * g / 365,
        "pop_ratio": rows[-1][1] / rows[0][1],
        "proj_2050_a": a[-1][2],
        "proj_2050_b": b[-1][2],
    }


if __name__ == "__main__":
    s = summary(load())
    print("years            %d-%d" % (s["first_year"], s["last_year"]))
    print("population last  %,d".replace("%,d", "{:,}").format(s["population_last"]))
    print("share first      %.1f m3/yr" % s["share_first"])
    print("share today      %.1f m3/yr  (%.0f litres/day)" % (s["share_today"], s["litres_per_day"]))
    print("crosses 1000     %.2f -> year %d" % (s["cross_1000"], math.floor(s["cross_1000"])))
    print("crosses 500      %.2f -> year %d" % (s["cross_500"], math.floor(s["cross_500"])))
    print("growth           %.4f /yr" % s["growth"])
    print("litres/day       %.0f" % s["litres_per_day"])
    print("daily figure drop %.1f litres over a year, %.3f litres per day"
          % (s["daily_figure_drop_per_year"], s["daily_figure_drop_per_day"]))
    print("pop ratio        %.2fx" % s["pop_ratio"])
    print("2050 projection  %.0f m3 (constant) / %.0f m3 (slowing)" % (s["proj_2050_a"], s["proj_2050_b"]))

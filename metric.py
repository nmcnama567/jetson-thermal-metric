#!/usr/bin/env python3
"""Area-loading metric for fanless sealed box PCs.

Computes, for every product in products.csv:

    M   = Q / (A_wetted * dT_allow)   [W/m^2K]  -- average heat-transfer
          coefficient the whole exterior must deliver at the rated corner
    W/L = Q / envelope volume         [W/L]     -- vendor density figure

Free convection on fin fields supplies h ~ 2-6 W/m^2K and envelope radiation
an effective 2-4, so still air tops out around M ~ 6-8. A product above ~8 is
banking on chassis conduction, duty-cycle throttling, or a kinder rating
corner. See README.md for the full methodology.

Usage:  python3 metric.py [products.csv]
Prints the table ranked by M (most aggressive loading first) and writes it
to ranked.md.
"""

import csv
import sys
from pathlib import Path

FREE_AIR_CEILING = 8.0  # W/m^2K, approx. still-air convection + radiation limit


def load(csv_path):
    rows = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            q = float(r["q_w"])
            dt = float(r["dt_k"])
            a = float(r["a_wetted_m2"])
            vol = float(r["env_vol_l"])
            rows.append(
                {
                    "product": r["product"],
                    "module": r["module_config"],
                    "q": q,
                    "dt": dt,
                    "a": a,
                    "vol": vol,
                    "note": r.get("note", "").strip(),
                    "m": q / (a * dt),
                    "wl": q / vol,
                }
            )
    return rows


def fmt_num(x):
    s = f"{x:g}"
    return s


def build_table(rows):
    header = [
        "#",
        "Product",
        "Module / config",
        "Q (W)",
        "ΔT (K)",
        "A_wetted (m²)",
        "M (W/m²K)",
        "W/L",
    ]
    body = []
    for i, r in enumerate(sorted(rows, key=lambda r: r["m"], reverse=True), 1):
        m_cell = f"{r['m']:.1f}"
        flag = " *" if r["m"] > FREE_AIR_CEILING else ""
        body.append(
            [
                str(i),
                r["product"],
                r["module"],
                fmt_num(r["q"]),
                fmt_num(r["dt"]),
                fmt_num(r["a"]),
                m_cell + flag,
                f"{r['wl']:.1f}",
            ]
        )
    return header, body


def print_text(header, body):
    widths = [max(len(h), *(len(row[i]) for row in body)) for i, h in enumerate(header)]
    line = "  ".join(h.ljust(w) for h, w in zip(header, widths))
    print(line)
    print("  ".join("-" * w for w in widths))
    for row in body:
        print("  ".join(c.ljust(w) for c, w in zip(row, widths)))
    print()
    print(f"* M above the ~{FREE_AIR_CEILING:g} W/m²K free-air ceiling: the rating "
          "leans on mount conduction, throttling, or a kinder corner.")


def write_markdown(header, body, rows, out_path):
    lines = [
        "# Ranked area loading — M = Q / (A_wetted × ΔT_allow)",
        "",
        "Ranked most aggressive first. Entries marked `*` demand more than the",
        f"~{FREE_AIR_CEILING:g} W/m²K that still-air convection plus radiation can supply.",
        "",
        "| " + " | ".join(header) + " |",
        "|" + "|".join("---" for _ in header) + "|",
    ]
    for row in body:
        lines.append("| " + " | ".join(row) + " |")
    notes = [r for r in sorted(rows, key=lambda r: r["m"], reverse=True) if r["note"]]
    if notes:
        lines += ["", "**Notes**", ""]
        for r in notes:
            lines.append(f"- **{r['product']}** — {r['note']}")
    lines.append("")
    Path(out_path).write_text("\n".join(lines), encoding="utf-8")


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "products.csv"
    rows = load(csv_path)
    header, body = build_table(rows)
    print_text(header, body)
    out = Path(__file__).parent / "ranked.md"
    write_markdown(header, body, rows, out)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()

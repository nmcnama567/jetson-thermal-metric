#!/usr/bin/env python3
"""Area-loading metric for fanless sealed box PCs.

Computes, for every product in products.csv:

    M       = Q / (A_wetted * dT_allow)   [W/m^2K]  -- average heat-transfer
              coefficient the whole exterior must deliver at the rated corner
    ceiling = h_conv + h_r° ε (A_env / A_wetted)    -- that product's own
              still-air supply per wetted m^2
    W/L     = Q / envelope volume         [W/L]     -- vendor density figure

The still-air ceiling is geometry-dependent, because the two supplies scale
differently: convection acts on the wetted area (h_conv here from the Simons
flat-plate form 1.42*(dT/L)^0.25 at the envelope height -- an overestimate
for deep choked fin channels, where it can fall toward ~1.5 W/m^2K), while
radiation leaves only from the projected envelope, adding
7.54 * (A_env/A_wetted) effective at eps 0.9. A deep fin deck (augmentation
8+) tops out near ~6 W/m^2K, a shallow-ribbed box near ~10, a bare box at
~11-12. A product whose M exceeds its own ceiling is banking on chassis
conduction, duty-cycle throttling, or a kinder rating corner. See README.md
for the full methodology.

Usage:  python3 metric.py [products.csv]
Prints the table ranked by M (most aggressive loading first) and writes it
to ranked.md.
"""

import csv
import sys
from pathlib import Path

H_R_EPS = 7.54  # W/m^2K, linearized radiation at eps 0.9, 333 K mean film


def ceiling(dt, height, a_env, a_wetted):
    """Per-product still-air supply per wetted m^2."""
    h_conv = 1.42 * (dt / height) ** 0.25
    return h_conv + H_R_EPS * (a_env / a_wetted)


def load(csv_path):
    rows = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            q = float(r["q_w"])
            dt = float(r["dt_k"])
            a = float(r["a_wetted_m2"])
            a_env = float(r["a_env_m2"])
            height = float(r["height_m"])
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
                    "ceiling": ceiling(dt, height, a_env, a),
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
        "Own ceiling",
        "W/L",
    ]
    body = []
    for i, r in enumerate(sorted(rows, key=lambda r: r["m"], reverse=True), 1):
        m_cell = f"{r['m']:.1f}"
        flag = " *" if r["m"] > r["ceiling"] else ""
        body.append(
            [
                str(i),
                r["product"],
                r["module"],
                fmt_num(r["q"]),
                fmt_num(r["dt"]),
                fmt_num(r["a"]),
                m_cell + flag,
                f"~{r['ceiling']:.1f}",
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
    print("* M above that product's own still-air ceiling "
          "(convection + envelope radiation on its own geometry): the rating "
          "leans on mount conduction, throttling, or a kinder corner.")


def write_markdown(header, body, rows, out_path):
    lines = [
        "# Ranked area loading — M = Q / (A_wetted × ΔT_allow)",
        "",
        "Ranked most aggressive first. Each product is judged against its own",
        "still-air ceiling (convection + envelope radiation for its own geometry);",
        "entries marked `*` demand more than their own ceiling supplies.",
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

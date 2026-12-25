"""
Programming Assignment 2: Ecosystem Analysis - Food Chain and Energy Flow
Course      : ES-301 (Energy & Environmental Engineering / EEES) - CSE-B
Semester    : July-Dec 2026
Date        : 18.12.2026
Deadline    : 25.12.2026
Faculty     : Dr Namita Saxena
Student     : Kripa

Usage:
    python ecosystem_energy_flow.py          # Interactive input mode
    python ecosystem_energy_flow.py --demo   # Run with sample dataset
"""

import sys
from pathlib import Path

TRANSFER_RATE = 0.10  # Lindeman's 10% energy transfer law

TROPHIC_LEVELS = [
    ("T1", "Producers"),
    ("T2", "Primary Consumers"),
    ("T3", "Secondary Consumers"),
    ("T4", "Tertiary Consumers"),
]

SAMPLE_ECOSYSTEMS = [
    ("Forest", 45000.0),
    ("Grassland", 12000.0),
]


def get_positive_float(prompt):
    """Prompt until the user provides a strictly positive float."""
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("    [!] Energy must be greater than 0. Please re-enter.")
                continue
            return value
        except ValueError:
            print("    [!] Invalid number. Please enter a numeric value.")


def simulate_energy_flow(ecosystem_name, initial_energy):
    """Simulate trophic energy transfer using the 10% law across 4 levels."""
    rows = []
    available = initial_energy

    for index, (code, label) in enumerate(TROPHIC_LEVELS):
        is_last = index == len(TROPHIC_LEVELS) - 1
        transferred = 0.0 if is_last else available * TRANSFER_RATE
        lost = 0.0 if is_last else available - transferred
        pct_of_initial = (available / initial_energy) * 100.0

        rows.append({
            "code": code,
            "level": label,
            "available": available,
            "lost": lost,
            "transferred": transferred,
            "pct_of_initial": pct_of_initial,
        })
        available = transferred

    total_lost = sum(r["lost"] for r in rows)
    return {
        "name": ecosystem_name,
        "initial_energy": initial_energy,
        "rows": rows,
        "total_lost": total_lost,
        "apex_energy": rows[-1]["available"],
    }


def print_ecosystem_table(sim):
    """Print energy distribution table for a single ecosystem."""
    print(f"\n--- {sim['name']} Ecosystem (Initial Producer Energy: {sim['initial_energy']:,.2f} kcal) ---")
    print(
        f"{'Code':<6}{'Trophic Level':<22}{'Available (kcal)':>18}"
        f"{'Lost 90% (kcal)':>18}{'Transferred 10%':>18}{'% of T1':>10}"
    )
    print("-" * 92)
    for r in sim["rows"]:
        print(
            f"{r['code']:<6}{r['level']:<22}{r['available']:>18,.2f}"
            f"{r['lost']:>18,.2f}{r['transferred']:>18,.2f}{r['pct_of_initial']:>9.2f}%"
        )
    print("-" * 92)
    print(
        f"Total Energy Lost During Transfers (T1 -> T4): {sim['total_lost']:,.2f} kcal "
        f"({(sim['total_lost'] / sim['initial_energy']) * 100:.2f}% of initial producer energy)"
    )


def print_comparison(sim1, sim2):
    """Print side-by-side comparison and terminal ASCII chart."""
    print("\n" + "=" * 92)
    print(f"ECOSYSTEM COMPARISON: {sim1['name'].upper()} vs. {sim2['name'].upper()}")
    print("=" * 92)
    print(
        f"{'Trophic Level':<22}{sim1['name'] + ' (kcal)':>20}"
        f"{sim2['name'] + ' (kcal)':>20}{'Ratio (' + sim1['name'] + ':' + sim2['name'] + ')':>24}"
    )
    print("-" * 92)
    for r1, r2 in zip(sim1["rows"], sim2["rows"]):
        ratio = r1["available"] / r2["available"] if r2["available"] else 0.0
        print(
            f"{r1['level']:<22}{r1['available']:>20,.2f}{r2['available']:>20,.2f}"
            f"{ratio:>22.2f}:1"
        )
    print("-" * 92)

    higher = sim1 if sim1["initial_energy"] >= sim2["initial_energy"] else sim2
    print(
        f"Higher Productivity Ecosystem: {higher['name']} "
        f"(Apex energy: {higher['apex_energy']:,.2f} kcal)"
    )

    max_val = max(sim1["initial_energy"], sim2["initial_energy"])
    print("\nASCII ENERGY PYRAMID (Linear Scale Relative to Highest Producer Energy):")
    for r1, r2 in zip(sim1["rows"], sim2["rows"]):
        b1 = "#" * max(1, int(round((r1["available"] / max_val) * 30)))
        b2 = "=" * max(1, int(round((r2["available"] / max_val) * 30)))
        print(f"  {r1['code']} {sim1['name']:<10} | {b1:<30} {r1['available']:>10,.2f} kcal")
        print(f"     {sim2['name']:<10} | {b2:<30} {r2['available']:>10,.2f} kcal")


def generate_chart(sim1, sim2, output_path):
    """Plot linear & log-scale grouped bar charts comparing both ecosystems."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(
            "\n[i] matplotlib is not installed; skipped PNG chart export. "
            "Install it with 'pip install matplotlib' to generate PNG graphs."
        )
        return

    levels = [label for _, label in TROPHIC_LEVELS]
    vals1 = [r["available"] for r in sim1["rows"]]
    vals2 = [r["available"] for r in sim2["rows"]]
    x = list(range(len(levels)))
    width = 0.36

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.2))
    fig.suptitle(
        f"Trophic Energy Flow Comparison (10% Law): {sim1['name']} vs {sim2['name']}",
        fontsize=13.5,
        fontweight="bold",
    )

    for ax, use_log, title in [
        (ax1, False, "Linear Scale (Energy Available)"),
        (ax2, True, "Log Scale (Shows Higher Trophic Levels Clearly)"),
    ]:
        pos1 = [i - width / 2 for i in x]
        pos2 = [i + width / 2 for i in x]
        b1 = ax.bar(pos1, vals1, width, label=sim1["name"], color="#1f7a5c")
        b2 = ax.bar(pos2, vals2, width, label=sim2["name"], color="#d99326")

        ax.set_xticks(x)
        ax.set_xticklabels(levels, rotation=15, ha="right")
        ax.set_ylabel("Energy Available (kcal)")
        ax.set_title(title)
        if use_log:
            ax.set_yscale("log")
        ax.grid(axis="y", linestyle="--", alpha=0.45)
        ax.set_axisbelow(True)
        ax.legend()

        for bar in list(b1) + list(b2):
            h = bar.get_height()
            offset = h * 1.15 if use_log else h + max(vals1 + vals2) * 0.015
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                offset,
                f"{h:,.0f}",
                ha="center",
                va="bottom",
                fontsize=7.5,
            )

    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    plt.savefig(output_path, dpi=150)
    plt.close(fig)
    print(f"\n[+] Saved graphical chart to: {output_path}")


def main():
    use_demo = "--demo" in sys.argv
    print("ES-301 Assignment 2: Ecosystem Analysis - Food Chain & Energy Flow")
    print("Student: Kripa | Faculty: Dr Namita Saxena")

    if use_demo:
        print("\n[Mode: Demo Dataset - Forest vs. Grassland]")
        (name1, e1), (name2, e2) = SAMPLE_ECOSYSTEMS
    else:
        choice = input("\nUse sample dataset (Forest & Grassland)? (y/n): ").strip().lower()
        if choice == "y":
            (name1, e1), (name2, e2) = SAMPLE_ECOSYSTEMS
        else:
            name1 = input("\nEnter name of first ecosystem (e.g., Forest): ").strip() or "Ecosystem 1"
            e1 = get_positive_float(f"  Initial producer energy for {name1} (kcal): ")
            name2 = input("Enter name of second ecosystem (e.g., Grassland): ").strip() or "Ecosystem 2"
            e2 = get_positive_float(f"  Initial producer energy for {name2} (kcal): ")

    sim1 = simulate_energy_flow(name1, e1)
    sim2 = simulate_energy_flow(name2, e2)

    print_ecosystem_table(sim1)
    print_ecosystem_table(sim2)
    print_comparison(sim1, sim2)

    chart_file = Path(__file__).with_name("energy_flow_comparison.png")
    generate_chart(sim1, sim2, chart_file)


if __name__ == "__main__":
    main()

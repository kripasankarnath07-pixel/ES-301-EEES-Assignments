"""
Programming Assignment 1: Renewable Energy Consumption and Efficiency Analysis
Course      : ES-301 (Energy & Environmental Engineering / EEES) - CSE-B
Semester    : July-Dec 2026
Date        : 18.12.2026
Deadline    : 25.12.2026
Faculty     : Dr Namita Saxena
Student     : Kripa

Usage:
    python renewable_energy_analysis.py          # Interactive input mode
    python renewable_energy_analysis.py --demo   # Run with sample dataset
"""

import sys
from pathlib import Path

# Source metadata: classification and typical conversion efficiency (%)
ENERGY_METADATA = {
    "Coal": {"category": "Non-Renewable", "efficiency": 35.0},
    "Petroleum": {"category": "Non-Renewable", "efficiency": 38.0},
    "Solar": {"category": "Renewable", "efficiency": 20.0},
    "Wind": {"category": "Renewable", "efficiency": 42.0},
    "Biomass": {"category": "Renewable", "efficiency": 28.0},
}

SAMPLE_DATA = {
    "Coal": 18500.0,
    "Petroleum": 6200.0,
    "Solar": 12400.0,
    "Wind": 9800.0,
    "Biomass": 3100.0,
}


def get_energy_inputs():
    """Collect non-negative energy generation values (kWh) from the user."""
    print("\nEnter energy generated (in kWh) for each source:")
    data = {}
    for source, meta in ENERGY_METADATA.items():
        while True:
            try:
                raw = input(f"  {source} ({meta['category']}): ").strip()
                value = float(raw)
                if value < 0:
                    print("    [!] Value cannot be negative. Please re-enter.")
                    continue
                data[source] = value
                break
            except ValueError:
                print("    [!] Invalid number. Please enter a numeric value.")
    return data


def analyze_energy(data):
    """Compute contributions, renewable split, efficiency metrics, and peak source."""
    total_energy = sum(data.values())
    if total_energy == 0:
        raise ValueError("Total energy generation must be greater than 0 kWh.")

    breakdown = []
    renewable_total = 0.0
    non_renewable_total = 0.0
    weighted_efficiency = 0.0
    total_primary_input = 0.0

    for source, kwh in data.items():
        meta = ENERGY_METADATA[source]
        category = meta["category"]
        eff = meta["efficiency"]
        pct = (kwh / total_energy) * 100.0
        est_input = kwh / (eff / 100.0) if eff > 0 else 0.0

        weighted_efficiency += (kwh * eff) / total_energy
        total_primary_input += est_input

        if category == "Renewable":
            renewable_total += kwh
        else:
            non_renewable_total += kwh

        breakdown.append({
            "source": source,
            "category": category,
            "kwh": kwh,
            "percent": pct,
            "efficiency": eff,
            "est_input": est_input,
        })

    max_source = max(breakdown, key=lambda item: item["kwh"])
    overall_system_efficiency = (total_energy / total_primary_input) * 100.0

    return {
        "total_energy": total_energy,
        "renewable_total": renewable_total,
        "renewable_pct": (renewable_total / total_energy) * 100.0,
        "non_renewable_total": non_renewable_total,
        "non_renewable_pct": (non_renewable_total / total_energy) * 100.0,
        "weighted_efficiency": weighted_efficiency,
        "overall_system_efficiency": overall_system_efficiency,
        "total_primary_input": total_primary_input,
        "max_source": max_source,
        "breakdown": breakdown,
    }


def print_report(results):
    """Print formatted summary table and terminal ASCII bar chart."""
    print("\n" + "=" * 78)
    print("RENEWABLE ENERGY CONSUMPTION & EFFICIENCY ANALYSIS REPORT")
    print("=" * 78)
    header = (
        f"{'Source':<12}{'Category':<16}{'Energy (kWh)':>14}"
        f"{'Share (%)':>11}{'Typ. Eff.(%)':>14}{'Est. Input':>11}"
    )
    print(header)
    print("-" * 78)

    for item in results["breakdown"]:
        print(
            f"{item['source']:<12}{item['category']:<16}{item['kwh']:>14,.2f}"
            f"{item['percent']:>10.2f}%{item['efficiency']:>13.1f}%{item['est_input']:>11,.0f}"
        )

    print("-" * 78)
    print(f"{'TOTAL':<28}{results['total_energy']:>14,.2f}{'100.00%':>11}")
    print("=" * 78)

    print("\nCLASSIFICATION SUMMARY:")
    print(
        f"  Total Renewable Energy     : {results['renewable_total']:,.2f} kWh "
        f"({results['renewable_pct']:.2f}%)"
    )
    print(
        f"  Total Non-Renewable Energy : {results['non_renewable_total']:,.2f} kWh "
        f"({results['non_renewable_pct']:.2f}%)"
    )

    peak = results["max_source"]
    print("\nKEY HIGHLIGHTS:")
    print(
        f"  Maximum Contributing Source: {peak['source']} ({peak['category']}) "
        f"- {peak['kwh']:,.2f} kWh ({peak['percent']:.2f}%)"
    )
    print(
        f"  Weighted Avg. Efficiency   : {results['weighted_efficiency']:.2f}% "
        f"(Overall Output/Input: {results['overall_system_efficiency']:.2f}%)"
    )
    print(f"  Est. Primary Energy Input  : {results['total_primary_input']:,.2f} kWh")

    if results["renewable_pct"] >= 50:
        status = "Positive transition (>50% renewable share)."
    elif results["renewable_pct"] >= 25:
        status = "Moderate renewable adoption; expand solar/wind capacity."
    else:
        status = "Heavy fossil-fuel dependency; urgent clean-energy shift needed."
    print(f"  Sustainability Assessment  : {status}")

    print("\nASCII BAR CHART (Percentage Contribution):")
    for item in results["breakdown"]:
        bar_len = int(round(item["percent"] / 2.0))
        bar = "#" * bar_len
        print(f"  {item['source']:<10} | {bar:<25} {item['percent']:5.2f}%")


def generate_charts(results, output_path):
    """Generate side-by-side bar graph and pie chart using matplotlib if available."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(
            "\n[i] matplotlib is not installed; skipped PNG chart export. "
            "Install it with 'pip install matplotlib' to generate PNG graphs."
        )
        return

    labels = [item["source"] for item in results["breakdown"]]
    values = [item["kwh"] for item in results["breakdown"]]
    colors = [
        "#2e9e62" if item["category"] == "Renewable" else "#c95a49"
        for item in results["breakdown"]
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.2))
    fig.suptitle(
        "Energy Consumption & Source Contribution Analysis",
        fontsize=14,
        fontweight="bold",
    )

    bars = ax1.bar(labels, values, color=colors, edgecolor="#222222", linewidth=0.7)
    ax1.set_title("Energy Generated by Source (kWh)")
    ax1.set_ylabel("Energy (kWh)")
    ax1.grid(axis="y", linestyle="--", alpha=0.45)
    ax1.set_axisbelow(True)

    for bar, item in zip(bars, results["breakdown"]):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + max(values) * 0.02,
            f"{item['kwh']:,.0f}\n({item['percent']:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=8.5,
        )

    ax1.set_ylim(0, max(values) * 1.2)

    from matplotlib.patches import Patch
    legend_handles = [
        Patch(facecolor="#2e9e62", label="Renewable"),
        Patch(facecolor="#c95a49", label="Non-Renewable"),
    ]
    ax1.legend(handles=legend_handles, loc="upper right")

    ax2.pie(
        values,
        labels=labels,
        colors=colors,
        autopct="%1.1f%%",
        startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
    )
    ax2.set_title("Percentage Contribution Share")

    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    plt.savefig(output_path, dpi=150)
    plt.close(fig)
    print(f"\n[+] Saved graphical chart to: {output_path}")


def main():
    use_demo = "--demo" in sys.argv
    print("ES-301 Assignment 1: Renewable Energy Consumption & Efficiency Analysis")
    print("Student: Kripa | Faculty: Dr Namita Saxena")

    if use_demo:
        print("\n[Mode: Demo Dataset]")
        data = SAMPLE_DATA.copy()
    else:
        choice = input("\nUse sample dataset? (y/n): ").strip().lower()
        data = SAMPLE_DATA.copy() if choice == "y" else get_energy_inputs()

    try:
        results = analyze_energy(data)
    except ValueError as err:
        print(f"\n[!] Error: {err}")
        sys.exit(1)

    print_report(results)
    chart_file = Path(__file__).with_name("energy_comparison_chart.png")
    generate_charts(results, chart_file)


if __name__ == "__main__":
    main()

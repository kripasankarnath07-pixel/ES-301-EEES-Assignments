"""
Programming Assignment 5: Rainwater Harvesting and Water Conservation Calculator
Course      : ES-301 (Energy & Environmental Engineering / EEES) - CSE-B
Semester    : July-Dec 2026
Date        : 18.12.2026
Deadline    : 25.12.2026
Faculty     : Dr Namita Saxena
Student     : Kripa

Formula:
    V = (A * R * C) / 1000
    where V = Rainwater harvested (m^3), A = Rooftop area (m^2),
    R = Annual rainfall (mm), C = Collection efficiency (decimal, 0-1)

Usage:
    python rainwater_harvesting.py          # Interactive input mode
    python rainwater_harvesting.py --demo   # Run with sample dataset
"""

import sys
from pathlib import Path

SAMPLE_DATA = {
    "area_m2": 1200.0,
    "rainfall_mm": 950.0,
    "efficiency": 0.85,
    "people": 80,
    "daily_consumption_l": 100.0,
}


def get_float(prompt, min_val=0.0, max_val=None, strict_min=False):
    """Prompt until a valid numeric value within bounds is entered."""
    while True:
        try:
            value = float(input(prompt).strip())
            if (strict_min and value <= min_val) or (not strict_min and value < min_val):
                cmp_op = ">" if strict_min else ">="
                print(f"    [!] Value must be {cmp_op} {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"    [!] Value must be <= {max_val}.")
                continue
            return value
        except ValueError:
            print("    [!] Invalid number. Please enter a numeric value.")


def get_int(prompt, min_val=1):
    """Prompt until a valid integer >= min_val is entered."""
    while True:
        try:
            value = int(input(prompt).strip())
            if value < min_val:
                print(f"    [!] Value must be >= {min_val}.")
                continue
            return value
        except ValueError:
            print("    [!] Invalid integer. Please enter a whole number.")


def collect_inputs():
    """Gather rooftop, rainfall, and occupancy inputs interactively."""
    print("\nEnter Building / Campus Rainwater Harvesting Inputs:")
    return {
        "area_m2": get_float("  Rooftop area A (m^2): ", 0, strict_min=True),
        "rainfall_mm": get_float("  Annual rainfall R (mm): ", 0, strict_min=True),
        "efficiency": get_float("  Collection efficiency C (0 to 1, e.g., 0.85): ", 0.0, 1.0, strict_min=True),
        "people": get_int("  Number of people (residents/students): ", 1),
        "daily_consumption_l": get_float("  Daily water consumption per person (litres/day): ", 0, strict_min=True),
    }


def calculate_harvesting(data):
    """Compute rainwater harvested, annual demand, fulfillment percentage, and deficit/surplus."""
    harvested_m3 = (data["area_m2"] * data["rainfall_mm"] * data["efficiency"]) / 1000.0
    harvested_l = harvested_m3 * 1000.0

    daily_total_demand_l = data["people"] * data["daily_consumption_l"]
    annual_demand_l = daily_total_demand_l * 365.0
    annual_demand_m3 = annual_demand_l / 1000.0

    fulfillment_pct = (harvested_m3 / annual_demand_m3) * 100.0
    capped_fulfillment_pct = min(fulfillment_pct, 100.0)
    balance_m3 = harvested_m3 - annual_demand_m3
    days_covered = harvested_l / daily_total_demand_l

    return {
        "data": data,
        "harvested_m3": harvested_m3,
        "harvested_l": harvested_l,
        "daily_total_demand_l": daily_total_demand_l,
        "annual_demand_l": annual_demand_l,
        "annual_demand_m3": annual_demand_m3,
        "fulfillment_pct": fulfillment_pct,
        "capped_fulfillment_pct": capped_fulfillment_pct,
        "balance_m3": balance_m3,
        "days_covered": days_covered,
        "monthly_avg_harvested_m3": harvested_m3 / 12.0,
        "monthly_avg_demand_m3": annual_demand_m3 / 12.0,
    }


def suggest_measures(results):
    """Return practical water conservation measures tailored to coverage percentage."""
    measures = [
        "Install a first-flush diverter and mesh leaf filter on downpipes to improve collected water quality.",
        "Retrofit low-flow aerators, dual-flush cisterns, and sensor taps to reduce per-capita demand by 20-30%.",
        "Treat and reuse greywater (from sinks/showers) for gardening and toilet flushing.",
    ]
    pct = results["fulfillment_pct"]
    if pct >= 100:
        measures.append(
            "SURPLUS POTENTIAL: Build an underground storage sump and recharge pit to channel excess "
            "rainwater into the local aquifer."
        )
    elif pct >= 40:
        measures.append(
            "STRONG POTENTIAL: Add dedicated rainwater storage tanks to cut municipal/groundwater "
            "dependency significantly during peak summer months."
        )
    else:
        measures.append(
            "SUPPLEMENTAL POTENTIAL: Combine rooftop harvesting with groundwater recharge pits, "
            "check dams, and drip irrigation for campus greenery."
        )
    measures.append("Conduct routine leak audits on overhead tanks, valves, and distribution pipelines.")
    return measures


def print_report(results):
    """Display rainwater harvesting report and ASCII comparison chart."""
    d = results["data"]
    print("\n" + "=" * 78)
    print("RAINWATER HARVESTING & WATER CONSERVATION REPORT")
    print("=" * 78)
    print("INPUT PARAMETERS:")
    print(f"  Rooftop Catchment Area (A)   : {d['area_m2']:,.2f} m^2")
    print(f"  Annual Rainfall (R)          : {d['rainfall_mm']:,.2f} mm")
    print(f"  Collection Efficiency (C)    : {d['efficiency']:.2f} ({d['efficiency'] * 100:.0f}%)")
    print(f"  Number of Occupants          : {d['people']}")
    print(f"  Daily Consumption / Person   : {d['daily_consumption_l']:,.2f} L/day")

    print("\nCALCULATED RESULTS (Formula: V = A * R * C / 1000):")
    print(
        f"  Potential Rainwater Harvested: {results['harvested_m3']:,.2f} m^3/year "
        f"({results['harvested_l']:,.0f} L/year)"
    )
    print(
        f"  Annual Water Demand          : {results['annual_demand_m3']:,.2f} m^3/year "
        f"({results['annual_demand_l']:,.0f} L/year)"
    )
    print(
        f"  Monthly Avg. Harvested/Demand: {results['monthly_avg_harvested_m3']:,.2f} m^3 / "
        f"{results['monthly_avg_demand_m3']:,.2f} m^3"
    )
    print(f"  Demand Fulfilled by Rainwater: {results['fulfillment_pct']:.2f}%")
    print(f"  Equivalent Days Covered      : {results['days_covered']:.1f} days/year")

    if results["balance_m3"] >= 0:
        print(
            f"  Annual Water Surplus         : +{results['balance_m3']:,.2f} m^3 "
            f"(+{results['balance_m3'] * 1000:,.0f} L)"
        )
    else:
        deficit = abs(results["balance_m3"])
        print(
            f"  Remaining Annual Deficit     : {deficit:,.2f} m^3 "
            f"({deficit * 1000:,.0f} L from municipal/groundwater)"
        )

    max_val = max(results["harvested_m3"], results["annual_demand_m3"])
    h_bar = "#" * max(1, int(round((results["harvested_m3"] / max_val) * 35)))
    d_bar = "=" * max(1, int(round((results["annual_demand_m3"] / max_val) * 35)))
    print("\nASCII WATER BUDGET COMPARISON:")
    print(f"  Rainwater Harvested | {h_bar:<35} {results['harvested_m3']:,.2f} m^3")
    print(f"  Annual Water Demand | {d_bar:<35} {results['annual_demand_m3']:,.2f} m^3")

    print("\nSUGGESTED WATER CONSERVATION MEASURES:")
    for idx, measure in enumerate(suggest_measures(results), start=1):
        print(f"  {idx}. {measure}")


def generate_chart(results, output_path):
    """Plot annual water budget bar chart and demand fulfillment pie chart."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(
            "\n[i] matplotlib is not installed; skipped PNG chart export. "
            "Install it with 'pip install matplotlib' to generate PNG graphs."
        )
        return

    deficit = max(0.0, results["annual_demand_m3"] - results["harvested_m3"])
    labels = ["Rainwater\nHarvested", "Annual\nDemand", "Remaining\nDeficit"]
    values = [results["harvested_m3"], results["annual_demand_m3"], deficit]
    colors = ["#2b8cbe", "#4a6572", "#d95f43"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.0))
    fig.suptitle("Rainwater Harvesting & Annual Water Demand Analysis", fontsize=13.5, fontweight="bold")

    bars = ax1.bar(labels, values, color=colors, edgecolor="#222222", linewidth=0.7)
    ax1.set_ylabel("Volume (m^3 / year)")
    ax1.set_title("Annual Water Budget")
    ax1.grid(axis="y", linestyle="--", alpha=0.45)
    ax1.set_axisbelow(True)
    ax1.set_ylim(0, max(values) * 1.2)

    for bar, val in zip(bars, values):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            val + max(values) * 0.025,
            f"{val:,.1f} m^3",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    covered = min(results["harvested_m3"], results["annual_demand_m3"])
    pie_vals = [covered, max(0.0, results["annual_demand_m3"] - covered)]
    pie_labels = ["Rainwater Fulfilled", "External Supply Needed"]
    if pie_vals[1] == 0:
        pie_vals = [1]
        pie_labels = ["100% Demand Fulfilled"]
        pie_colors = ["#2b8cbe"]
    else:
        pie_colors = ["#2b8cbe", "#d95f43"]

    ax2.pie(
        pie_vals,
        labels=pie_labels,
        colors=pie_colors,
        autopct="%1.1f%%",
        startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
    )
    ax2.set_title("Share of Annual Water Demand Covered")

    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    plt.savefig(output_path, dpi=150)
    plt.close(fig)
    print(f"\n[+] Saved graphical chart to: {output_path}")


def main():
    use_demo = "--demo" in sys.argv
    print("ES-301 Assignment 5: Rainwater Harvesting & Water Conservation Calculator")
    print("Student: Kripa | Faculty: Dr Namita Saxena")

    if use_demo:
        print("\n[Mode: Demo Dataset - College Hostel Block]")
        data = SAMPLE_DATA.copy()
    else:
        choice = input("\nUse sample dataset (College Hostel Block)? (y/n): ").strip().lower()
        data = SAMPLE_DATA.copy() if choice == "y" else collect_inputs()

    results = calculate_harvesting(data)
    print_report(results)

    chart_file = Path(__file__).with_name("water_budget_chart.png")
    generate_chart(results, chart_file)


if __name__ == "__main__":
    main()

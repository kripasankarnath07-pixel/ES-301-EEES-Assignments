"""
Programming Assignment 4: Environmental Pollution Monitoring and Analysis
Course      : ES-301 (Energy & Environmental Engineering / EEES) - CSE-B
Semester    : July-Dec 2026
Date        : 18.12.2026
Deadline    : 25.12.2026
Faculty     : Dr Namita Saxena
Student     : Kripa

Usage:
    python pollution_monitoring.py          # Interactive input mode
    python pollution_monitoring.py --demo   # Run with sample dataset
"""

import sys
from pathlib import Path

# Standard safe reference limits (CPCB India / WHO / BIS guidelines)
SAFE_AQI_LIMIT = 100.0
PH_MIN = 6.5
PH_MAX = 8.5
SAFE_TURBIDITY_NTU = 5.0
MIN_HEALTHY_DO_MGL = 5.0

SAMPLE_DATA = {
    "aqi": 178.0,
    "ph": 6.1,
    "turbidity": 8.4,
    "dissolved_oxygen": 4.2,
    "noise_db": 74.0,
    "noise_limit": 55.0,
}


def classify_aqi(aqi):
    """Classify AQI value using the CPCB India Air Quality Index scale."""
    if aqi <= 50:
        return "Good", "Minimal impact."
    if aqi <= 100:
        return "Satisfactory", "Minor breathing discomfort to sensitive people."
    if aqi <= 200:
        return "Moderate", "Discomfort to people with lung, asthma, or heart disease."
    if aqi <= 300:
        return "Poor", "Breathing discomfort on prolonged exposure."
    if aqi <= 400:
        return "Very Poor", "Respiratory illness on prolonged exposure."
    return "Severe", "Health impacts even on healthy people; serious risk."


def get_float(prompt, min_val=None, max_val=None):
    """Prompt until a valid numeric value within optional bounds is provided."""
    while True:
        try:
            value = float(input(prompt).strip())
            if min_val is not None and value < min_val:
                print(f"    [!] Value must be >= {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"    [!] Value must be <= {max_val}.")
                continue
            return value
        except ValueError:
            print("    [!] Invalid input. Enter a numeric value.")


def collect_inputs():
    """Gather air, water, and noise pollution measurements interactively."""
    print("\nEnter Environmental Monitoring Measurements:")
    return {
        "aqi": get_float("  Air Quality Index (AQI, 0-500): ", 0, 500),
        "ph": get_float("  Water pH (0-14): ", 0, 14),
        "turbidity": get_float("  Water Turbidity (NTU, >=0): ", 0),
        "dissolved_oxygen": get_float("  Dissolved Oxygen (mg/L, >0): ", 0.1),
        "noise_db": get_float("  Recorded Noise Level (dB, >=0): ", 0),
        "noise_limit": get_float("  User-defined Permissible Noise Limit (dB, >0): ", 1),
    }


def analyze_pollution(data):
    """Evaluate compliance and compute normalized severity index (100 = threshold)."""
    aqi_cat, aqi_impact = classify_aqi(data["aqi"])
    ph_in_range = PH_MIN <= data["ph"] <= PH_MAX
    if data["ph"] < PH_MIN:
        ph_status = f"Acidic (below {PH_MIN})"
        ph_dev = PH_MIN - data["ph"]
    elif data["ph"] > PH_MAX:
        ph_status = f"Alkaline (above {PH_MAX})"
        ph_dev = data["ph"] - PH_MAX
    else:
        ph_status = f"Normal ({PH_MIN}-{PH_MAX})"
        ph_dev = 0.0

    turb_exceed = data["turbidity"] > SAFE_TURBIDITY_NTU
    do_low = data["dissolved_oxygen"] < MIN_HEALTHY_DO_MGL
    noise_diff = data["noise_db"] - data["noise_limit"]
    noise_exceed = noise_diff > 0

    # Normalized Pollution Severity Index (100% = exactly at safe threshold)
    aqi_score = (data["aqi"] / SAFE_AQI_LIMIT) * 100.0
    ph_score = (
        100.0 + (ph_dev / 1.0) * 50.0
        if ph_dev > 0
        else (abs(data["ph"] - 7.5) / 1.0) * 100.0
    )
    turb_score = (data["turbidity"] / SAFE_TURBIDITY_NTU) * 100.0
    do_score = (MIN_HEALTHY_DO_MGL / data["dissolved_oxygen"]) * 100.0
    noise_score = (data["noise_db"] / data["noise_limit"]) * 100.0

    scores = [
        {"parameter": "Air Quality (AQI)", "measured": f"{data['aqi']:.1f}", "limit": f"<= {SAFE_AQI_LIMIT:.0f}", "score": aqi_score, "exceeds": data["aqi"] > SAFE_AQI_LIMIT},
        {"parameter": "Water pH", "measured": f"{data['ph']:.2f}", "limit": f"{PH_MIN}-{PH_MAX}", "score": ph_score, "exceeds": not ph_in_range},
        {"parameter": "Water Turbidity", "measured": f"{data['turbidity']:.2f} NTU", "limit": f"<= {SAFE_TURBIDITY_NTU:.1f} NTU", "score": turb_score, "exceeds": turb_exceed},
        {"parameter": "Dissolved Oxygen", "measured": f"{data['dissolved_oxygen']:.2f} mg/L", "limit": f">= {MIN_HEALTHY_DO_MGL:.1f} mg/L", "score": do_score, "exceeds": do_low},
        {"parameter": "Noise Level", "measured": f"{data['noise_db']:.1f} dB", "limit": f"<= {data['noise_limit']:.1f} dB", "score": noise_score, "exceeds": noise_exceed},
    ]

    most_polluted = max(scores, key=lambda item: item["score"])

    return {
        "data": data,
        "aqi_category": aqi_cat,
        "aqi_impact": aqi_impact,
        "ph_in_range": ph_in_range,
        "ph_status": ph_status,
        "turb_exceed": turb_exceed,
        "do_low": do_low,
        "noise_diff": noise_diff,
        "noise_exceed": noise_exceed,
        "scores": scores,
        "most_polluted": most_polluted,
    }


def get_control_measures(results):
    """Return actionable prevention and control measures for exceeded parameters."""
    measures = []
    if results["data"]["aqi"] > SAFE_AQI_LIMIT:
        measures.append(
            "AIR POLLUTION: Promote public transport/EVs, restrict open burning, "
            "install electrostatic precipitators/scrubbers in industries, and expand green belts."
        )
    if not results["ph_in_range"]:
        measures.append(
            "WATER pH: Neutralize acidic/alkaline industrial effluents before discharge "
            "using lime/chemical dosing and inspect catchment runoff sources."
        )
    if results["turb_exceed"]:
        measures.append(
            "WATER TURBIDITY: Apply coagulation, flocculation, and sand/membrane filtration; "
            "prevent soil erosion and untreated sewage intrusion into water bodies."
        )
    if results["do_low"]:
        measures.append(
            "DISSOLVED OXYGEN: Reduce organic sewage and fertilizer runoff causing eutrophication; "
            "use mechanical aeration in stagnant lakes or treatment ponds."
        )
    if results["noise_exceed"]:
        measures.append(
            "NOISE POLLUTION: Enforce no-honking/silence zones, install acoustic barriers and "
            "silencers on machinery, and restrict high-noise activities during night hours."
        )
    if not measures:
        measures.append(
            "All monitored parameters are within safe limits. Maintain regular monitoring, "
            "preventive maintenance, and public environmental awareness."
        )
    return measures


def print_report(results):
    """Display pollution analysis report, ASCII severity chart, and control measures."""
    d = results["data"]
    print("\n" + "=" * 82)
    print("ENVIRONMENTAL POLLUTION MONITORING & ANALYSIS REPORT")
    print("=" * 82)
    print(f"  Air Quality (AQI)   : {d['aqi']:.1f} -> {results['aqi_category']} ({results['aqi_impact']})")
    print(f"  Water pH            : {d['ph']:.2f} -> {results['ph_status']}")
    print(
        f"  Water Turbidity     : {d['turbidity']:.2f} NTU -> "
        f"{'ABOVE safe limit (5.0 NTU)' if results['turb_exceed'] else 'Within safe limit (<=5.0 NTU)'}"
    )
    print(
        f"  Dissolved Oxygen    : {d['dissolved_oxygen']:.2f} mg/L -> "
        f"{'LOW / Stressed (<5.0 mg/L)' if results['do_low'] else 'Healthy (>=5.0 mg/L)'}"
    )
    if results["noise_exceed"]:
        noise_msg = f"EXCEEDS limit by +{results['noise_diff']:.1f} dB"
    else:
        noise_msg = f"Within limit ({abs(results['noise_diff']):.1f} dB margin)"
    print(f"  Noise Level         : {d['noise_db']:.1f} dB (Limit: {d['noise_limit']:.1f} dB) -> {noise_msg}")

    print("\nNORMALIZED SEVERITY SCORE TABLE (100% = Safe Threshold):")
    print(f"  {'Parameter':<20}{'Measured':>14}{'Safe Limit':>16}{'Severity':>12}{'Status':>12}")
    print("  " + "-" * 74)
    for item in results["scores"]:
        status = "CRITICAL" if item["exceeds"] else "SAFE"
        print(
            f"  {item['parameter']:<20}{item['measured']:>14}{item['limit']:>16}"
            f"{item['score']:>11.2f}%{status:>12}"
        )

    mp = results["most_polluted"]
    print("\n" + "-" * 82)
    print(f"MOST POLLUTED PARAMETER: {mp['parameter']} (Severity Index: {mp['score']:.2f}%)")
    print("-" * 82)

    print("\nASCII SEVERITY CHART (Threshold = 100% marked with '|'):")
    for item in results["scores"]:
        bar_len = int(round(item["score"] / 6.0))
        bar = "#" * bar_len
        print(f"  {item['parameter']:<18} {bar:<32} {item['score']:6.2f}%")

    print("\nSUGGESTED PREVENTION & CONTROL MEASURES:")
    for idx, measure in enumerate(get_control_measures(results), start=1):
        print(f"  {idx}. {measure}")


def generate_chart(results, output_path):
    """Plot normalized pollution severity levels against the 100% safe threshold."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(
            "\n[i] matplotlib is not installed; skipped PNG chart export. "
            "Install it with 'pip install matplotlib' to generate PNG graphs."
        )
        return

    labels = [item["parameter"] for item in results["scores"]]
    scores = [item["score"] for item in results["scores"]]
    colors = ["#c94a3c" if item["exceeds"] else "#2e9e62" for item in results["scores"]]

    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    bars = ax.bar(labels, scores, color=colors, edgecolor="#222222", linewidth=0.7)
    ax.axhline(100, color="#111111", linestyle="--", linewidth=1.4, label="Safe Threshold (100%)")

    ax.set_title(
        "Environmental Pollution Severity Comparison (Normalized to Safe Limits)",
        fontsize=13,
        fontweight="bold",
    )
    ax.set_ylabel("Severity Index (% of Safe Limit)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)
    ax.set_ylim(0, max(max(scores), 110) * 1.2)
    ax.legend(loc="upper right")

    for bar, score in zip(bars, scores):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            score + max(scores) * 0.025,
            f"{score:.1f}%",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close(fig)
    print(f"\n[+] Saved graphical chart to: {output_path}")


def main():
    use_demo = "--demo" in sys.argv
    print("ES-301 Assignment 4: Environmental Pollution Monitoring & Analysis")
    print("Student: Kripa | Faculty: Dr Namita Saxena")

    if use_demo:
        print("\n[Mode: Demo Dataset - Urban Monitoring Station Zone C]")
        data = SAMPLE_DATA.copy()
    else:
        choice = input("\nUse sample dataset? (y/n): ").strip().lower()
        data = SAMPLE_DATA.copy() if choice == "y" else collect_inputs()

    results = analyze_pollution(data)
    print_report(results)

    chart_file = Path(__file__).with_name("pollution_levels_chart.png")
    generate_chart(results, chart_file)


if __name__ == "__main__":
    main()

"""
Programming Assignment 3: Biodiversity Assessment and Conservation Analysis
Course      : ES-301 (Energy & Environmental Engineering / EEES) - CSE-B
Semester    : July-Dec 2026
Date        : 18.12.2026
Deadline    : 25.12.2026
Faculty     : Dr Namita Saxena
Student     : Kripa

Usage:
    python biodiversity_assessment.py          # Interactive mode (optional additions)
    python biodiversity_assessment.py --demo   # Run with sample dataset
"""

import math
import sys
from pathlib import Path

# Local ecosystem survey dataset: Satpura Forest Fringe Biodiversity Survey
SAMPLE_SPECIES = [
    {"name": "Teak Tree", "scientific": "Tectona grandis", "type": "Plant", "category": "Common", "count": 420},
    {"name": "Neem Tree", "scientific": "Azadirachta indica", "type": "Plant", "category": "Common", "count": 310},
    {"name": "Sal Tree", "scientific": "Shorea robusta", "type": "Plant", "category": "Common", "count": 280},
    {"name": "Ghost Tree", "scientific": "Sterculia urens", "type": "Plant", "category": "Endangered", "count": 14},
    {"name": "Malabar Mahogany", "scientific": "Kingiodendron pinnatum", "type": "Plant", "category": "Endemic", "count": 28},
    {"name": "Indian Peafowl", "scientific": "Pavo cristatus", "type": "Animal", "category": "Common", "count": 145},
    {"name": "Spotted Deer", "scientific": "Axis axis", "type": "Animal", "category": "Common", "count": 190},
    {"name": "Bengal Tiger", "scientific": "Panthera tigris", "type": "Animal", "category": "Endangered", "count": 6},
    {"name": "Indian Pangolin", "scientific": "Manis crassicaudata", "type": "Animal", "category": "Endangered", "count": 9},
    {"name": "Indian Giant Squirrel", "scientific": "Ratufa indica", "type": "Animal", "category": "Endemic", "count": 38},
]

VALID_TYPES = {"plant": "Plant", "animal": "Animal"}
VALID_CATEGORIES = {"common": "Common", "endangered": "Endangered", "endemic": "Endemic"}


def add_custom_species(records):
    """Interactively append additional species records to the dataset."""
    while True:
        more = input("\nAdd another species record? (y/n): ").strip().lower()
        if more != "y":
            break

        name = input("  Common Name: ").strip()
        if not name:
            print("    [!] Species name cannot be empty.")
            continue
        scientific = input("  Scientific Name (optional): ").strip() or "N/A"

        while True:
            t_in = input("  Type (Plant/Animal): ").strip().lower()
            if t_in in VALID_TYPES:
                sp_type = VALID_TYPES[t_in]
                break
            print("    [!] Enter 'Plant' or 'Animal'.")

        while True:
            c_in = input("  Category (Common/Endangered/Endemic): ").strip().lower()
            if c_in in VALID_CATEGORIES:
                category = VALID_CATEGORIES[c_in]
                break
            print("    [!] Enter 'Common', 'Endangered', or 'Endemic'.")

        while True:
            try:
                count = int(input("  Number of individuals: ").strip())
                if count <= 0:
                    print("    [!] Population count must be greater than 0.")
                    continue
                break
            except ValueError:
                print("    [!] Enter a valid whole number.")

        records.append({
            "name": name,
            "scientific": scientific,
            "type": sp_type,
            "category": category,
            "count": count,
        })
        print(f"    [+] Added '{name}' ({sp_type}, {category}, {count}).")


def analyze_biodiversity(records):
    """Compute species richness, population totals, category splits, and Shannon index."""
    if not records:
        raise ValueError("Biodiversity dataset is empty.")

    total_species = len(records)
    total_population = sum(r["count"] for r in records)
    lowest_species = min(records, key=lambda r: r["count"])
    highest_species = max(records, key=lambda r: r["count"])

    category_stats = {}
    for cat in ("Common", "Endangered", "Endemic"):
        items = [r for r in records if r["category"] == cat]
        category_stats[cat] = {
            "species_count": len(items),
            "species_pct": (len(items) / total_species) * 100.0,
            "population": sum(r["count"] for r in items),
            "population_pct": (sum(r["count"] for r in items) / total_population) * 100.0,
            "items": items,
        }

    plant_count = sum(1 for r in records if r["type"] == "Plant")
    animal_count = sum(1 for r in records if r["type"] == "Animal")

    shannon_index = 0.0
    for r in records:
        p = r["count"] / total_population
        if p > 0:
            shannon_index -= p * math.log(p)

    return {
        "records": records,
        "total_species": total_species,
        "total_population": total_population,
        "plant_count": plant_count,
        "animal_count": animal_count,
        "lowest_species": lowest_species,
        "highest_species": highest_species,
        "category_stats": category_stats,
        "shannon_index": shannon_index,
    }


def suggest_conservation_measures(results):
    """Generate targeted conservation recommendations based on recorded data."""
    measures = []
    endang = results["category_stats"]["Endangered"]
    endemic = results["category_stats"]["Endemic"]
    lowest = results["lowest_species"]

    if endang["species_count"] > 0:
        names = ", ".join(item["name"] for item in endang["items"])
        measures.append(
            f"URGENT - Endangered Species Protection ({names}): Enforce strict anti-poaching "
            "patrols, establish buffer zones, and initiate captive breeding / seed-bank "
            "programs (ex-situ conservation)."
        )
    if endang["species_pct"] >= 20.0:
        measures.append(
            f"HABITAT ALERT ({endang['species_pct']:.1f}% species endangered): Declare the area "
            "a high-priority conservation zone and restrict logging, mining, and construction."
        )
    if endemic["species_count"] > 0:
        names = ", ".join(item["name"] for item in endemic["items"])
        measures.append(
            f"ENDEMIC PRESERVATION ({names}): Protect native micro-habitats and prevent the "
            "introduction of invasive alien species through periodic ecological monitoring."
        )
    measures.append(
        f"PRIORITY RECOVERY ({lowest['name']} - only {lowest['count']} individuals): "
        "Conduct quarterly population census using camera traps/quadrats and create "
        "wildlife corridors to maintain genetic diversity."
    )
    measures.append(
        "COMMUNITY & POLICY ACTION: Involve local communities via Joint Forest Management "
        "(JFM), eco-tourism incentives, and awareness campaigns to support long-term sustainability."
    )
    return measures


def print_report(results):
    """Display biodiversity database, analysis summary, and conservation report."""
    print("\n" + "=" * 92)
    print("BIODIVERSITY ASSESSMENT DATABASE & CONSERVATION REPORT")
    print("=" * 92)
    print(
        f"{'Species Name':<24}{'Scientific Name':<25}{'Type':<8}"
        f"{'Category':<13}{'Count':>8}{'Pop. Share':>12}"
    )
    print("-" * 92)
    for r in results["records"]:
        share = (r["count"] / results["total_population"]) * 100.0
        print(
            f"{r['name']:<24}{r['scientific']:<25}{r['type']:<8}"
            f"{r['category']:<13}{r['count']:>8}{share:>11.2f}%"
        )
    print("-" * 92)

    print("\nPOPULATION ANALYSIS SUMMARY:")
    print(
        f"  Total Number of Species   : {results['total_species']} "
        f"(Plants: {results['plant_count']}, Animals: {results['animal_count']})"
    )
    print(f"  Total Population Count    : {results['total_population']:,} individuals")
    low = results["lowest_species"]
    high = results["highest_species"]
    print(
        f"  Lowest Population Species : {low['name']} ({low['type']}, {low['category']}) "
        f"- {low['count']} individuals"
    )
    print(
        f"  Highest Population Species: {high['name']} ({high['type']}, {high['category']}) "
        f"- {high['count']} individuals"
    )
    print(f"  Shannon-Wiener Index (H') : {results['shannon_index']:.4f}")

    print("\nCATEGORY BREAKDOWN:")
    for cat in ("Common", "Endangered", "Endemic"):
        st = results["category_stats"][cat]
        print(
            f"  {cat:<12}: {st['species_count']} species ({st['species_pct']:5.2f}% of species) | "
            f"{st['population']:>5} individuals ({st['population_pct']:5.2f}% of population)"
        )

    print("\nSUGGESTED CONSERVATION MEASURES:")
    for idx, measure in enumerate(suggest_conservation_measures(results), start=1):
        print(f"  {idx}. {measure}")


def generate_chart(results, output_path):
    """Create horizontal bar chart of species populations and category pie chart."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(
            "\n[i] matplotlib is not installed; skipped PNG chart export. "
            "Install it with 'pip install matplotlib' to generate PNG graphs."
        )
        return

    color_map = {"Common": "#2e9e62", "Endangered": "#c94a3c", "Endemic": "#3872b0"}
    sorted_recs = sorted(results["records"], key=lambda r: r["count"])
    names = [r["name"] for r in sorted_recs]
    counts = [r["count"] for r in sorted_recs]
    colors = [color_map[r["category"]] for r in sorted_recs]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.6))
    fig.suptitle("Local Ecosystem Biodiversity Assessment", fontsize=14, fontweight="bold")

    bars = ax1.barh(names, counts, color=colors, edgecolor="#222222", linewidth=0.6)
    ax1.set_title("Population by Species")
    ax1.set_xlabel("Number of Individuals")
    ax1.grid(axis="x", linestyle="--", alpha=0.45)
    ax1.set_axisbelow(True)
    for bar, count in zip(bars, counts):
        ax1.text(count + max(counts) * 0.015, bar.get_y() + bar.get_height() / 2, str(count), va="center", fontsize=8.5)
    ax1.set_xlim(0, max(counts) * 1.15)

    cats = ["Common", "Endangered", "Endemic"]
    cat_counts = [results["category_stats"][c]["species_count"] for c in cats]
    cat_colors = [color_map[c] for c in cats]
    ax2.pie(
        cat_counts,
        labels=cats,
        colors=cat_colors,
        autopct="%1.1f%%",
        startangle=120,
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
    )
    ax2.set_title("Species Distribution by Conservation Category")

    plt.tight_layout(rect=[0, 0.02, 1, 0.93])
    plt.savefig(output_path, dpi=150)
    plt.close(fig)
    print(f"\n[+] Saved graphical chart to: {output_path}")


def main():
    use_demo = "--demo" in sys.argv
    print("ES-301 Assignment 3: Biodiversity Assessment & Conservation Analysis")
    print("Student: Kripa | Faculty: Dr Namita Saxena")

    records = [dict(item) for item in SAMPLE_SPECIES]
    if use_demo:
        print("\n[Mode: Demo Dataset - Satpura Forest Fringe Survey]")
    else:
        add_custom_species(records)

    results = analyze_biodiversity(records)
    print_report(results)

    chart_file = Path(__file__).with_name("biodiversity_chart.png")
    generate_chart(results, chart_file)


if __name__ == "__main__":
    main()

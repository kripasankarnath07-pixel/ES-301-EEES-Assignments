# Programming Assignment 1: Renewable Energy Consumption and Efficiency Analysis

**Module 1 — Introduction to Energy Science**  
**Course:** ES-301 / EEES / CSE-B / July–Dec 2026 | **Date:** 18.12.2026 | **Deadline:** 25th Dec 2026  
**Faculty:** Dr Namita Saxena | **Student:** Kripa  
**Program:** [`renewable_energy_analysis.py`](renewable_energy_analysis.py)

---

## Objective
To develop a Python program for analysing different energy sources and calculating their efficiency and contribution to sustainable energy production.

## Problem Statement
Accept energy consumption/generation data (in kWh) from five energy sources — **coal, petroleum, solar, wind, and biomass** — classify them as renewable or non-renewable, calculate percentage contributions and totals, identify the dominant source, evaluate efficiency metrics, and generate graphical comparisons (bar graph and pie chart).

---

## Algorithm

1. **Start**.
2. Define metadata for the five energy sources:
   - Non-Renewable: `Coal` (typical efficiency 35%), `Petroleum` (38%)
   - Renewable: `Solar` (20%), `Wind` (42%), `Biomass` (28%)
3. Choose input mode (`--demo` sample dataset or interactive user input).
4. Read energy generated (in kWh) for each of the five sources, validating that every value is numeric and non-negative.
5. Compute `total_energy = sum(all five energy values)`. If `total_energy == 0`, display an error and exit.
6. Initialize `renewable_total = 0`, `non_renewable_total = 0`, `weighted_efficiency = 0`, and `total_primary_input = 0`.
7. For each energy source:
   - Calculate `percentage = (kwh / total_energy) * 100`.
   - Calculate estimated primary input: `est_input = kwh / (efficiency / 100)`.
   - Accumulate `weighted_efficiency += (kwh * efficiency) / total_energy`.
   - Accumulate `total_primary_input += est_input`.
   - If the source is classified as `Renewable`, add `kwh` to `renewable_total`; otherwise add it to `non_renewable_total`.
8. Calculate `overall_system_efficiency = (total_energy / total_primary_input) * 100`.
9. Identify the energy source with the maximum `kwh` contribution (`max_source`).
10. Display the summary table, renewable vs. non-renewable totals, maximum source, efficiency metrics, sustainability assessment, and an ASCII bar chart.
11. If `matplotlib` is available, generate a side-by-side **bar graph** and **pie chart** and save it as `energy_comparison_chart.png`.
12. **Stop**.

---

## Flowchart

```mermaid
flowchart TD
    A(["Start"]) --> B["Load source metadata<br/>(Coal, Petroleum, Solar, Wind, Biomass)"]
    B --> C{"Use demo dataset?"}
    C -- Yes --> D["Load sample kWh values"]
    C -- No --> E["Input kWh for each source<br/>(validate >= 0)"]
    D --> F["Compute total_energy = sum(values)"]
    E --> F
    F --> G{"total_energy > 0?"}
    G -- No --> H["Print error & exit"]
    H --> Z(["End"])
    G -- Yes --> I["For each source: compute % share,<br/>est. primary input & weighted efficiency"]
    I --> J["Classify into Renewable vs Non-Renewable<br/>and sum both totals"]
    J --> K["Identify maximum contributing source"]
    K --> L["Display summary table, totals,<br/>efficiency metrics & ASCII chart"]
    L --> M{"matplotlib installed?"}
    M -- Yes --> N["Save Bar Graph + Pie Chart<br/>(energy_comparison_chart.png)"]
    M -- No --> O["Show install note & continue"]
    N --> Z
    O --> Z
```

---

## Graphical Comparison

![Energy Consumption and Source Contribution Chart](energy_comparison_chart.svg)

---

## Sample Input and Output

### Command
```bash
python renewable_energy_analysis.py --demo
```

### Sample Input (kWh)
| Source | Category | Energy Generated (kWh) | Typical Conversion Efficiency (%) |
| :--- | :--- | ---: | ---: |
| Coal | Non-Renewable | 18,500 | 35.0% |
| Petroleum | Non-Renewable | 6,200 | 38.0% |
| Solar | Renewable | 12,400 | 20.0% |
| Wind | Renewable | 9,800 | 42.0% |
| Biomass | Renewable | 3,100 | 28.0% |

### Sample Output
```text
ES-301 Assignment 1: Renewable Energy Consumption & Efficiency Analysis
Student: Kripa | Faculty: Dr Namita Saxena

[Mode: Demo Dataset]

==============================================================================
RENEWABLE ENERGY CONSUMPTION & EFFICIENCY ANALYSIS REPORT
==============================================================================
Source      Category          Energy (kWh)  Share (%)  Typ. Eff.(%) Est. Input
------------------------------------------------------------------------------
Coal        Non-Renewable        18,500.00     37.00%         35.0%     52,857
Petroleum   Non-Renewable         6,200.00     12.40%         38.0%     16,316
Solar       Renewable            12,400.00     24.80%         20.0%     62,000
Wind        Renewable             9,800.00     19.60%         42.0%     23,333
Biomass     Renewable             3,100.00      6.20%         28.0%     11,071
------------------------------------------------------------------------------
TOTAL                            50,000.00    100.00%
==============================================================================

CLASSIFICATION SUMMARY:
  Total Renewable Energy     : 25,300.00 kWh (50.60%)
  Total Non-Renewable Energy : 24,700.00 kWh (49.40%)

KEY HIGHLIGHTS:
  Maximum Contributing Source: Coal (Non-Renewable) - 18,500.00 kWh (37.00%)
  Weighted Avg. Efficiency   : 32.59% (Overall Output/Input: 30.20%)
  Est. Primary Energy Input  : 165,577.69 kWh
  Sustainability Assessment  : Positive transition (>50% renewable share).

ASCII BAR CHART (Percentage Contribution):
  Coal       | ##################        37.00%
  Petroleum  | ######                    12.40%
  Solar      | ############              24.80%
  Wind       | ##########                19.60%
  Biomass    | ###                        6.20%
```

---

## Conclusion
In the analysed 50,000 kWh energy mix, **renewable sources collectively supply 50.60% (25,300 kWh)** while **non-renewable sources supply 49.40% (24,700 kWh)**. Although renewables hold a slight majority, **coal remains the single largest individual source at 37.00% (18,500 kWh)**, indicating that further expansion of high-efficiency wind and solar capacity (with storage) is needed to lower carbon emissions and raise overall sustainability. The program achieves a weighted average conversion efficiency of **32.59%** and provides both tabular and visual comparisons for quick decision-making.

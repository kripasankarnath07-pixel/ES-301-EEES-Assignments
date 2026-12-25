# Programming Assignment 5: Rainwater Harvesting and Water Conservation Calculator

**Module 5 — Social Issues and the Environment**  
**Course:** ES-301 / EEES / CSE-B / July–Dec 2026 | **Date:** 18.12.2026 | **Deadline:** 25th Dec 2026  
**Faculty:** Dr Namita Saxena | **Student:** Kripa  
**Program:** [`rainwater_harvesting.py`](rainwater_harvesting.py)

---

## Objective
To develop a water conservation calculator in Python that estimates rooftop rainwater harvesting potential and promotes sustainable water management.

## Problem Statement
Estimate the annual rainwater harvesting potential for a residential building or college campus using:

$$V = \frac{A \times R \times C}{1000}$$

where:
- **V** = Rainwater harvested (m³)
- **A** = Rooftop catchment area (m²)
- **R** = Annual rainfall (mm)
- **C** = Collection efficiency (decimal, `0 < C <= 1`)

Calculate annual water demand from occupancy and daily per-capita usage, estimate the percentage of demand fulfilled, and suggest suitable water conservation measures.

---

## Algorithm

1. **Start**.
2. Read inputs (from `--demo` dataset or validated interactive input):
   - Rooftop area `A` (m², > 0)
   - Annual rainfall `R` (mm, > 0)
   - Collection efficiency `C` (`0 < C <= 1`)
   - Number of people `N` (integer, ≥ 1)
   - Daily water consumption per person `D` (litres/day, > 0)
3. Compute rainwater harvested:
   - `harvested_m3 = (A * R * C) / 1000`
   - `harvested_l = harvested_m3 * 1000`
4. Compute annual water demand:
   - `daily_total_demand_l = N * D`
   - `annual_demand_l = daily_total_demand_l * 365`
   - `annual_demand_m3 = annual_demand_l / 1000`
5. Calculate:
   - `fulfillment_pct = (harvested_m3 / annual_demand_m3) * 100`
   - `balance_m3 = harvested_m3 - annual_demand_m3` (positive = surplus, negative = deficit)
   - `days_covered = harvested_l / daily_total_demand_l`
6. Generate water conservation measures tailored to the fulfillment tier.
7. Display the water budget report, ASCII comparison bar chart, and conservation recommendations.
8. If `matplotlib` is installed, generate a bar chart (harvested vs. demand vs. deficit) and pie chart (share fulfilled) saved as `water_budget_chart.png`.
9. **Stop**.

---

## Flowchart

```mermaid
flowchart TD
    A(["Start"]) --> B{"Use demo dataset?"}
    B -- Yes --> C["Load Hostel Block values<br/>(A=1200, R=950, C=0.85, N=80, D=100)"]
    B -- No --> D["Input A (m²), R (mm), C (0-1),<br/>N (people), D (L/day) with validation"]
    C --> E["Compute V = (A * R * C) / 1000<br/>(and convert to litres)"]
    D --> E
    E --> F["Compute Annual Demand = N * D * 365 / 1000"]
    F --> G["Compute Fulfillment %,<br/>Balance (Surplus/Deficit) & Days Covered"]
    G --> H["Select tailored water<br/>conservation measures"]
    H --> I["Print report & ASCII water budget chart"]
    I --> J{"matplotlib installed?"}
    J -- Yes --> K["Save chart (water_budget_chart.png)"]
    J -- No --> L["Show install note & continue"]
    K --> Z(["End"])
    L --> Z
```

---

## Graphical Representation

![Rainwater Harvesting and Water Demand Chart](water_budget_chart.svg)

---

## Sample Input and Output

### Command
```bash
python rainwater_harvesting.py --demo
```

### Sample Input (College Hostel Block)
- Rooftop area (`A`): `1,200 m²`
- Annual rainfall (`R`): `950 mm`
- Collection efficiency (`C`): `0.85` (RCC roof with first-flush diverter)
- Occupants (`N`): `80` students
- Daily consumption per person (`D`): `100 L/day`

### Sample Output
```text
ES-301 Assignment 5: Rainwater Harvesting & Water Conservation Calculator
Student: Kripa | Faculty: Dr Namita Saxena

[Mode: Demo Dataset - College Hostel Block]

==============================================================================
RAINWATER HARVESTING & WATER CONSERVATION REPORT
==============================================================================
INPUT PARAMETERS:
  Rooftop Catchment Area (A)   : 1,200.00 m^2
  Annual Rainfall (R)          : 950.00 mm
  Collection Efficiency (C)    : 0.85 (85%)
  Number of Occupants          : 80
  Daily Consumption / Person   : 100.00 L/day

CALCULATED RESULTS (Formula: V = A * R * C / 1000):
  Potential Rainwater Harvested: 969.00 m^3/year (969,000 L/year)
  Annual Water Demand          : 2,920.00 m^3/year (2,920,000 L/year)
  Monthly Avg. Harvested/Demand: 80.75 m^3 / 243.33 m^3
  Demand Fulfilled by Rainwater: 33.18%
  Equivalent Days Covered      : 121.1 days/year
  Remaining Annual Deficit     : 1,951.00 m^3 (1,951,000 L from municipal/groundwater)

ASCII WATER BUDGET COMPARISON:
  Rainwater Harvested | ############                        969.00 m^3
  Annual Water Demand | =================================== 2,920.00 m^3

SUGGESTED WATER CONSERVATION MEASURES:
  1. Install a first-flush diverter and mesh leaf filter on downpipes to improve collected water quality.
  2. Retrofit low-flow aerators, dual-flush cisterns, and sensor taps to reduce per-capita demand by 20-30%.
  3. Treat and reuse greywater (from sinks/showers) for gardening and toilet flushing.
  4. SUPPLEMENTAL POTENTIAL: Combine rooftop harvesting with groundwater recharge pits, check dams, and drip irrigation for campus greenery.
  5. Conduct routine leak audits on overhead tanks, valves, and distribution pipelines.
```

---

## Conclusion
For a college hostel block with a **1,200 m² rooftop** receiving **950 mm** of annual rainfall at **85% collection efficiency**, rooftop harvesting can capture **969 m³ (969,000 litres) of water per year**. This satisfies **33.18%** of the annual demand (**2,920 m³**) — equivalent to roughly **121.1 days** of water supply for 80 residents. Pairing rainwater harvesting with low-flow fixtures, greywater recycling, and groundwater recharge pits substantially reduces dependence on external municipal and groundwater sources, supporting sustainable campus development.

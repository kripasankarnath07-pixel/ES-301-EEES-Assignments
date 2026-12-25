# Programming Assignment 2: Ecosystem Analysis — Food Chain and Energy Flow

**Module 2 — Ecosystems**  
**Course:** ES-301 / EEES / CSE-B / July–Dec 2026 | **Date:** 18.12.2026 | **Deadline:** 25th Dec 2026  
**Faculty:** Dr Namita Saxena | **Student:** Kripa  
**Program:** [`ecosystem_energy_flow.py`](ecosystem_energy_flow.py)

---

## Objective
To understand energy flow through different trophic levels using Python programming and verify Lindeman's 10% energy transfer law.

## Problem Statement
Simulate energy transfer across four trophic levels — **Producers (T1), Primary Consumers (T2), Secondary Consumers (T3), and Tertiary Consumers (T4)** — compute energy transferred and energy lost at each step, display tabular results, plot energy availability graphically, and compare two ecosystems (such as **Forest** and **Grassland**).

---

## Algorithm

1. **Start**.
2. Set `TRANSFER_RATE = 0.10` (10% energy transfer rule; remaining 90% is lost as heat/metabolism).
3. Define the trophic levels list: `[Producers, Primary Consumers, Secondary Consumers, Tertiary Consumers]`.
4. Read the names and initial producer energies (`E1 > 0`, in kcal) for two ecosystems (`Forest` and `Grassland` in `--demo` mode, or custom user input).
5. Define function `simulate_energy_flow(name, initial_energy)`:
   - Set `available = initial_energy`.
   - For each trophic level index `i` from `0` to `3`:
     - If `i < 3`: `transferred = available * 0.10`, `lost = available - transferred`.
     - Else (apex level T4): `transferred = 0`, `lost = 0`.
     - Compute `pct_of_initial = (available / initial_energy) * 100`.
     - Record the row and update `available = transferred`.
   - Compute `total_lost = sum(lost across T1..T3)`.
6. Run `simulate_energy_flow()` for both ecosystems.
7. Display an energy distribution table for each ecosystem.
8. Print a side-by-side comparison table showing the productivity ratio between the two ecosystems, identify the higher-productivity ecosystem, and print an ASCII energy pyramid.
9. If `matplotlib` is installed, save side-by-side **linear-scale and log-scale grouped bar charts** as `energy_flow_comparison.png`.
10. **Stop**.

---

## Flowchart

```mermaid
flowchart TD
    A(["Start"]) --> B["Set TRANSFER_RATE = 0.10<br/>Define T1 to T4 levels"]
    B --> C{"Use demo dataset?"}
    C -- Yes --> D["Load Forest (45,000 kcal)<br/>and Grassland (12,000 kcal)"]
    C -- No --> E["Input names and initial producer<br/>energies (> 0) for 2 ecosystems"]
    D --> F["Simulate T1 -> T2 -> T3 -> T4<br/>using 10% transfer & 90% loss"]
    E --> F
    F --> G["Print energy distribution tables<br/>for both ecosystems"]
    G --> H["Compare ecosystems, compute ratio<br/>and print ASCII energy pyramid"]
    H --> I{"matplotlib installed?"}
    I -- Yes --> J["Save Linear & Log Scale chart<br/>(energy_flow_comparison.png)"]
    I -- No --> K["Show install note & continue"]
    J --> Z(["End"])
    K --> Z
```

---

## Graphical Representation

![Trophic Energy Flow Comparison Chart](energy_flow_comparison.svg)

> Plotting on both **linear** and **logarithmic** scales makes the sharp exponential drop (90% loss per step) visually clear while keeping T3 and T4 values readable.

---

## Sample Input and Output

### Command
```bash
python ecosystem_energy_flow.py --demo
```

### Sample Input
- **Ecosystem 1 (Forest):** Initial Producer Energy = `45,000` kcal
- **Ecosystem 2 (Grassland):** Initial Producer Energy = `12,000` kcal

### Sample Output
```text
ES-301 Assignment 2: Ecosystem Analysis - Food Chain & Energy Flow
Student: Kripa | Faculty: Dr Namita Saxena

[Mode: Demo Dataset - Forest vs. Grassland]

--- Forest Ecosystem (Initial Producer Energy: 45,000.00 kcal) ---
Code  Trophic Level           Available (kcal)   Lost 90% (kcal)   Transferred 10%   % of T1
--------------------------------------------------------------------------------------------
T1    Producers                      45,000.00         40,500.00          4,500.00   100.00%
T2    Primary Consumers               4,500.00          4,050.00            450.00    10.00%
T3    Secondary Consumers               450.00            405.00             45.00     1.00%
T4    Tertiary Consumers                 45.00              0.00              0.00     0.10%
--------------------------------------------------------------------------------------------
Total Energy Lost During Transfers (T1 -> T4): 44,955.00 kcal (99.90% of initial producer energy)

--- Grassland Ecosystem (Initial Producer Energy: 12,000.00 kcal) ---
Code  Trophic Level           Available (kcal)   Lost 90% (kcal)   Transferred 10%   % of T1
--------------------------------------------------------------------------------------------
T1    Producers                      12,000.00         10,800.00          1,200.00   100.00%
T2    Primary Consumers               1,200.00          1,080.00            120.00    10.00%
T3    Secondary Consumers               120.00            108.00             12.00     1.00%
T4    Tertiary Consumers                 12.00              0.00              0.00     0.10%
--------------------------------------------------------------------------------------------
Total Energy Lost During Transfers (T1 -> T4): 11,988.00 kcal (99.90% of initial producer energy)

============================================================================================
ECOSYSTEM COMPARISON: FOREST vs. GRASSLAND
============================================================================================
Trophic Level              Forest (kcal)    Grassland (kcal)  Ratio (Forest:Grassland)
--------------------------------------------------------------------------------------------
Producers                      45,000.00           12,000.00                   3.75:1
Primary Consumers               4,500.00            1,200.00                   3.75:1
Secondary Consumers               450.00              120.00                   3.75:1
Tertiary Consumers                 45.00               12.00                   3.75:1
--------------------------------------------------------------------------------------------
Higher Productivity Ecosystem: Forest (Apex energy: 45.00 kcal)

ASCII ENERGY PYRAMID (Linear Scale Relative to Highest Producer Energy):
  T1 Forest     | ##############################  45,000.00 kcal
     Grassland  | ========                        12,000.00 kcal
  T2 Forest     | ###                              4,500.00 kcal
     Grassland  | =                                1,200.00 kcal
  T3 Forest     | #                                  450.00 kcal
     Grassland  | =                                  120.00 kcal
  T4 Forest     | #                                   45.00 kcal
     Grassland  | =                                   12.00 kcal
```

---

## Conclusion
The simulation confirms **Lindeman's 10% energy transfer law**: at every trophic transfer, 90% of energy is dissipated (primarily as metabolic heat), leaving only **0.10%** of initial producer energy at the tertiary consumer level (**45 kcal** in the forest vs. **12 kcal** in the grassland). Because the forest starts with **3.75× more producer energy**, it sustains 3.75× more energy at every higher trophic level. This sharp attenuation explains why natural food chains rarely extend beyond 4–5 trophic levels and why energy pyramids are always upright.

# Programming Assignment 4: Environmental Pollution Monitoring and Analysis

**Module 4 — Environmental Pollution**  
**Course:** ES-301 / EEES / CSE-B / July–Dec 2026 | **Date:** 18.12.2026 | **Deadline:** 25th Dec 2026  
**Faculty:** Dr Namita Saxena | **Student:** Kripa  
**Program:** [`pollution_monitoring.py`](pollution_monitoring.py)

---

## Objective
To analyse air, water, and noise pollution parameters against standard safe limits, identify the most severely polluted parameter, visualize comparisons, and recommend control measures.

## Problem Statement
Develop a Python-based environmental pollution monitoring system that accepts **AQI**, water **pH**, **turbidity (NTU)**, **dissolved oxygen (mg/L)**, and **noise level (dB)** along with a **user-defined permissible noise limit**, classifies AQI, verifies whether pH lies within **6.5–8.5**, identifies the most polluted parameter, generates graphs, and displays prevention/control measures.

---

## Algorithm

1. **Start**.
2. Set reference standards:
   - `SAFE_AQI_LIMIT = 100`, `PH_MIN = 6.5`, `PH_MAX = 8.5`, `SAFE_TURBIDITY_NTU = 5.0`, `MIN_HEALTHY_DO_MGL = 5.0`.
3. Read `aqi`, `ph`, `turbidity`, `dissolved_oxygen`, `noise_db`, and `noise_limit` (from `--demo` dataset or validated interactive input).
4. Classify `aqi` using CPCB India categories:
   - `0–50`: Good | `51–100`: Satisfactory | `101–200`: Moderate | `201–300`: Poor | `301–400`: Very Poor | `>400`: Severe.
5. Check whether `6.5 <= ph <= 8.5`; otherwise label it Acidic (`<6.5`) or Alkaline (`>8.5`).
6. Compare `turbidity > 5.0 NTU`, `dissolved_oxygen < 5.0 mg/L`, and `noise_db > noise_limit`.
7. Compute a **Normalized Severity Index** (where `100%` equals the safe threshold) so parameters with different units can be compared fairly:
   - `AQI Score = (aqi / 100) * 100`
   - `pH Score = 100 + (deviation outside [6.5, 8.5]) * 50` if outside range; else `(|ph - 7.5| / 1.0) * 100`
   - `Turbidity Score = (turbidity / 5.0) * 100`
   - `DO Score = (5.0 / dissolved_oxygen) * 100`
   - `Noise Score = (noise_db / noise_limit) * 100`
8. Identify `most_polluted = max(scores, key=score)`.
9. Build tailored prevention and control measures for every parameter that exceeds its safe limit.
10. Print the complete report, severity table, ASCII chart, and control measures.
11. If `matplotlib` is installed, generate `pollution_levels_chart.png`.
12. **Stop**.

---

## Flowchart

```mermaid
flowchart TD
    A(["Start"]) --> B["Define safe thresholds<br/>(AQI, pH 6.5-8.5, Turbidity, DO)"]
    B --> C{"Use demo dataset?"}
    C -- Yes --> D["Load Station Zone C readings"]
    C -- No --> E["Input AQI, pH, turbidity, DO,<br/>noise dB & permissible limit"]
    D --> F["Classify AQI (CPCB scale)<br/>Check pH, turbidity, DO & noise"]
    E --> F
    F --> G["Compute Normalized Severity Index<br/>(100% = Safe Threshold)"]
    G --> H["Identify most polluted parameter<br/>(highest severity score)"]
    H --> I["Select control measures for<br/>all exceeded parameters"]
    I --> J["Display report, severity table,<br/>ASCII chart & control measures"]
    J --> K{"matplotlib installed?"}
    K -- Yes --> L["Save chart (pollution_levels_chart.png)"]
    K -- No --> M["Show install note & continue"]
    L --> Z(["End"])
    M --> Z
```

---

## Graphical Representation

![Environmental Pollution Severity Index Chart](pollution_levels_chart.svg)

---

## Sample Input and Output

### Command
```bash
python pollution_monitoring.py --demo
```

### Sample Input (Urban Monitoring Station — Zone C)
| Parameter | Recorded Value | Safe Threshold |
| :--- | ---: | :--- |
| Air Quality Index (AQI) | `178` | `<= 100` (Satisfactory) |
| Water pH | `6.10` | `6.5 – 8.5` |
| Water Turbidity | `8.40 NTU` | `<= 5.0 NTU` |
| Dissolved Oxygen (DO) | `4.20 mg/L` | `>= 5.0 mg/L` |
| Noise Level | `74.0 dB` | `<= 55.0 dB` (user-defined limit) |

### Sample Output
```text
ES-301 Assignment 4: Environmental Pollution Monitoring & Analysis
Student: Kripa | Faculty: Dr Namita Saxena

[Mode: Demo Dataset - Urban Monitoring Station Zone C]

==================================================================================
ENVIRONMENTAL POLLUTION MONITORING & ANALYSIS REPORT
==================================================================================
  Air Quality (AQI)   : 178.0 -> Moderate (Discomfort to people with lung, asthma, or heart disease.)
  Water pH            : 6.10 -> Acidic (below 6.5)
  Water Turbidity     : 8.40 NTU -> ABOVE safe limit (5.0 NTU)
  Dissolved Oxygen    : 4.20 mg/L -> LOW / Stressed (<5.0 mg/L)
  Noise Level         : 74.0 dB (Limit: 55.0 dB) -> EXCEEDS limit by +19.0 dB

NORMALIZED SEVERITY SCORE TABLE (100% = Safe Threshold):
  Parameter                 Measured      Safe Limit    Severity      Status
  --------------------------------------------------------------------------
  Air Quality (AQI)            178.0          <= 100     178.00%    CRITICAL
  Water pH                      6.10         6.5-8.5     120.00%    CRITICAL
  Water Turbidity           8.40 NTU      <= 5.0 NTU     168.00%    CRITICAL
  Dissolved Oxygen         4.20 mg/L     >= 5.0 mg/L     119.05%    CRITICAL
  Noise Level                74.0 dB      <= 55.0 dB     134.55%    CRITICAL

----------------------------------------------------------------------------------
MOST POLLUTED PARAMETER: Air Quality (AQI) (Severity Index: 178.00%)
----------------------------------------------------------------------------------

ASCII SEVERITY CHART (Threshold = 100% marked with '|'):
  Air Quality (AQI)  ##############################     178.00%
  Water pH           ####################               120.00%
  Water Turbidity    ############################       168.00%
  Dissolved Oxygen   ####################               119.05%
  Noise Level        ######################             134.55%

SUGGESTED PREVENTION & CONTROL MEASURES:
  1. AIR POLLUTION: Promote public transport/EVs, restrict open burning, install electrostatic precipitators/scrubbers in industries, and expand green belts.
  2. WATER pH: Neutralize acidic/alkaline industrial effluents before discharge using lime/chemical dosing and inspect catchment runoff sources.
  3. WATER TURBIDITY: Apply coagulation, flocculation, and sand/membrane filtration; prevent soil erosion and untreated sewage intrusion into water bodies.
  4. DISSOLVED OXYGEN: Reduce organic sewage and fertilizer runoff causing eutrophication; use mechanical aeration in stagnant lakes or treatment ponds.
  5. NOISE POLLUTION: Enforce no-honking/silence zones, install acoustic barriers and silencers on machinery, and restrict high-noise activities during night hours.
```

---

## Conclusion
For the monitored sample station, **all five environmental indicators exceed their safe thresholds**. Using normalized severity indexing to compare heterogeneous units fairly, **Air Quality (AQI = 178, Moderate; Severity Index = 178.00%)** is identified as the **most polluted parameter**, closely followed by **Water Turbidity (8.40 NTU, 168.00%)** and **Noise Level (74.0 dB vs. 55.0 dB limit, 134.55%)**. Immediate multi-sector interventions—emission controls, effluent treatment with filtration and aeration, and acoustic regulation—are essential to restore safe environmental quality.

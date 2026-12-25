# ES-301 (EEES) — Programming Assignments

| Field | Details |
| :--- | :--- |
| **Student Name** | Kripa |
| **Course / Subject** | ES-301 — Energy & Environmental Engineering (EEES) |
| **Section** | CSE-B |
| **Semester** | July–Dec 2026 |
| **Assignment Date** | 18.12.2026 |
| **Submission Deadline** | 25th Dec 2026 |
| **Faculty** | Dr Namita Saxena |
| **Language** | Python 3 (with optional `matplotlib` for PNG export; built-in ASCII charts & included SVG graphs) |

> **Submission Note:** No hardcopy submission. Submit the URL of this GitHub repository in Google Classroom.

---

## Repository Structure

| # | Module | Assignment | Executable Code | Documentation & Chart |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Module 1 — Introduction to Energy Science | Renewable Energy Consumption and Efficiency Analysis | [`renewable_energy_analysis.py`](Assignment_1_Renewable_Energy/renewable_energy_analysis.py) | [`README.md`](Assignment_1_Renewable_Energy/README.md) · [`SVG Chart`](Assignment_1_Renewable_Energy/energy_comparison_chart.svg) |
| 2 | Module 2 — Ecosystems | Ecosystem Analysis — Food Chain and Energy Flow | [`ecosystem_energy_flow.py`](Assignment_2_Ecosystem_Energy_Flow/ecosystem_energy_flow.py) | [`README.md`](Assignment_2_Ecosystem_Energy_Flow/README.md) · [`SVG Chart`](Assignment_2_Ecosystem_Energy_Flow/energy_flow_comparison.svg) |
| 3 | Module 3 — Biodiversity and Its Conservation | Biodiversity Assessment and Conservation Analysis | [`biodiversity_assessment.py`](Assignment_3_Biodiversity_Assessment/biodiversity_assessment.py) | [`README.md`](Assignment_3_Biodiversity_Assessment/README.md) · [`SVG Chart`](Assignment_3_Biodiversity_Assessment/biodiversity_chart.svg) |
| 4 | Module 4 — Environmental Pollution | Environmental Pollution Monitoring and Analysis | [`pollution_monitoring.py`](Assignment_4_Pollution_Monitoring/pollution_monitoring.py) | [`README.md`](Assignment_4_Pollution_Monitoring/README.md) · [`SVG Chart`](Assignment_4_Pollution_Monitoring/pollution_levels_chart.svg) |
| 5 | Module 5 — Social Issues and the Environment | Rainwater Harvesting and Water Conservation Calculator | [`rainwater_harvesting.py`](Assignment_5_Rainwater_Harvesting/rainwater_harvesting.py) | [`README.md`](Assignment_5_Rainwater_Harvesting/README.md) · [`SVG Chart`](Assignment_5_Rainwater_Harvesting/water_budget_chart.svg) |

---

## How to Run

### Prerequisites
- Python 3.8 or newer (all 5 programs run cleanly using only the Python standard library).
- Optional (for generating `.png` graph files automatically):

```bash
pip install -r requirements.txt
```

### Execute Any Assignment

Each script supports **interactive input mode** (default) as well as a **`--demo` flag** that runs immediately with the documented sample dataset:

```bash
# Interactive mode
python Assignment_1_Renewable_Energy/renewable_energy_analysis.py

# Demo mode (reproduces documented sample outputs)
python Assignment_1_Renewable_Energy/renewable_energy_analysis.py --demo
python Assignment_2_Ecosystem_Energy_Flow/ecosystem_energy_flow.py --demo
python Assignment_3_Biodiversity_Assessment/biodiversity_assessment.py --demo
python Assignment_4_Pollution_Monitoring/pollution_monitoring.py --demo
python Assignment_5_Rainwater_Harvesting/rainwater_harvesting.py --demo
```

---

## Checklist Against Faculty Instructions

- [x] Executable programs for all 5 assignments
- [x] Step-by-step **algorithm** included in every assignment README
- [x] **Flowchart** (GitHub-rendered Mermaid diagram) included in every assignment README
- [x] **Sample input and output** included in every assignment README
- [x] **Graphical representation** (embedded SVG charts + runnable `matplotlib` PNG export + terminal ASCII charts)
- [x] **Conclusion** included in every assignment README

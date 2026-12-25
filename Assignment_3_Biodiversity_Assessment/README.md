# Programming Assignment 3: Biodiversity Assessment and Conservation Analysis

**Module 3 — Biodiversity and Its Conservation**  
**Course:** ES-301 / EEES / CSE-B / July–Dec 2026 | **Date:** 18.12.2026 | **Deadline:** 25th Dec 2026  
**Faculty:** Dr Namita Saxena | **Student:** Kripa  
**Program:** [`biodiversity_assessment.py`](biodiversity_assessment.py)

---

## Objective
To develop a simple biodiversity monitoring system using Python that records local species data, analyses population metrics, and recommends conservation actions.

## Problem Statement
Create a local ecosystem dataset containing plant and animal species, record population counts, classify species as **common, endangered, or endemic**, compute total species and population, identify the lowest-population species, calculate the percentage of endangered species, and suggest suitable conservation measures.

---

## Algorithm

1. **Start**.
2. Load the built-in biodiversity dataset (**Satpura Forest Fringe Survey**: 10 plant and animal species with common name, scientific name, type, category, and individual count).
3. If running in interactive mode, allow the user to optionally append new species records (validating non-empty name, type ∈ `{Plant, Animal}`, category ∈ `{Common, Endangered, Endemic}`, and count > 0).
4. Calculate `total_species = len(records)` and `total_population = sum(count)`.
5. Identify `lowest_species = min(records, key=count)` and `highest_species = max(records, key=count)`.
6. For each category (`Common`, `Endangered`, `Endemic`), compute:
   - `species_count` and `species_pct = (species_count / total_species) * 100`
   - `population` and `population_pct = (population / total_population) * 100`
7. Compute the **Shannon-Wiener Diversity Index**: `H' = -Σ(p_i * ln(p_i))`, where `p_i = count_i / total_population`.
8. Generate targeted conservation measures based on endangered species count/percentage, endemic species presence, and the lowest-population species.
9. Display the complete biodiversity database table, statistical summary, category breakdown, and conservation recommendations.
10. If `matplotlib` is installed, generate a horizontal species population bar chart and category distribution pie chart (`biodiversity_chart.png`).
11. **Stop**.

---

## Flowchart

```mermaid
flowchart TD
    A(["Start"]) --> B["Load local ecosystem dataset<br/>(10 plant & animal species)"]
    B --> C{"Interactive mode &<br/>add species?"}
    C -- Yes --> D["Read name, scientific name, type,<br/>category & count (validated)"]
    D --> C
    C -- No --> E["Compute total_species, total_population,<br/>plant/animal counts"]
    E --> F["Find lowest & highest population species"]
    F --> G["Group by Common, Endangered, Endemic<br/>& compute % of species and population"]
    G --> H["Compute Shannon-Wiener Index (H')"]
    H --> I["Generate tailored conservation measures"]
    I --> J["Print database, summary & report"]
    J --> K{"matplotlib installed?"}
    K -- Yes --> L["Save chart (biodiversity_chart.png)"]
    K -- No --> M["Show install note & continue"]
    L --> Z(["End"])
    M --> Z
```

---

## Graphical Representation

![Satpura Forest Fringe Biodiversity Chart](biodiversity_chart.svg)

---

## Sample Input and Output

### Command
```bash
python biodiversity_assessment.py --demo
```

### Sample Output
```text
ES-301 Assignment 3: Biodiversity Assessment & Conservation Analysis
Student: Kripa | Faculty: Dr Namita Saxena

[Mode: Demo Dataset - Satpura Forest Fringe Survey]

============================================================================================
BIODIVERSITY ASSESSMENT DATABASE & CONSERVATION REPORT
============================================================================================
Species Name            Scientific Name          Type    Category        Count  Pop. Share
--------------------------------------------------------------------------------------------
Teak Tree               Tectona grandis          Plant   Common            420      29.17%
Neem Tree               Azadirachta indica       Plant   Common            310      21.53%
Sal Tree                Shorea robusta           Plant   Common            280      19.44%
Ghost Tree              Sterculia urens          Plant   Endangered         14       0.97%
Malabar Mahogany        Kingiodendron pinnatum   Plant   Endemic            28       1.94%
Indian Peafowl          Pavo cristatus           Animal  Common            145      10.07%
Spotted Deer            Axis axis                Animal  Common            190      13.19%
Bengal Tiger            Panthera tigris          Animal  Endangered          6       0.42%
Indian Pangolin         Manis crassicaudata      Animal  Endangered          9       0.62%
Indian Giant Squirrel   Ratufa indica            Animal  Endemic            38       2.64%
--------------------------------------------------------------------------------------------

POPULATION ANALYSIS SUMMARY:
  Total Number of Species   : 10 (Plants: 5, Animals: 5)
  Total Population Count    : 1,440 individuals
  Lowest Population Species : Bengal Tiger (Animal, Endangered) - 6 individuals
  Highest Population Species: Teak Tree (Plant, Common) - 420 individuals
  Shannon-Wiener Index (H') : 1.7790

CATEGORY BREAKDOWN:
  Common      : 5 species (50.00% of species) |  1345 individuals (93.40% of population)
  Endangered  : 3 species (30.00% of species) |    29 individuals ( 2.01% of population)
  Endemic     : 2 species (20.00% of species) |    66 individuals ( 4.58% of population)

SUGGESTED CONSERVATION MEASURES:
  1. URGENT - Endangered Species Protection (Ghost Tree, Bengal Tiger, Indian Pangolin): Enforce strict anti-poaching patrols, establish buffer zones, and initiate captive breeding / seed-bank programs (ex-situ conservation).
  2. HABITAT ALERT (30.0% species endangered): Declare the area a high-priority conservation zone and restrict logging, mining, and construction.
  3. ENDEMIC PRESERVATION (Malabar Mahogany, Indian Giant Squirrel): Protect native micro-habitats and prevent the introduction of invasive alien species through periodic ecological monitoring.
  4. PRIORITY RECOVERY (Bengal Tiger - only 6 individuals): Conduct quarterly population census using camera traps/quadrats and create wildlife corridors to maintain genetic diversity.
  5. COMMUNITY & POLICY ACTION: Involve local communities via Joint Forest Management (JFM), eco-tourism incentives, and awareness campaigns to support long-term sustainability.
```

---

## Conclusion
The biodiversity survey covers **10 species (5 flora, 5 fauna)** totaling **1,440 individuals**, with a **Shannon-Wiener diversity index of 1.7790**. Although **common species dominate 93.40% of the total population**, **30.00% of the species (3 out of 10)** are **endangered** and represent just **2.01% (29 individuals)** of the population. The **Bengal Tiger (6 individuals)** has the lowest recorded count, highlighting the urgent need for combined *in-situ* protection (anti-poaching, buffer zones, wildlife corridors) and *ex-situ* measures (seed banks and breeding programs), alongside protection of the **2 endemic species (20.00%)**.

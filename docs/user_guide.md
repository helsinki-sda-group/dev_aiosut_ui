# AIOSut User Guide

*A practical guide for urban planners to explore simulated traffic, noise, and air quality scenarios in the AI-based Optimisation Tool for Sustainable Urban Planning (AIOSut).*

---

## 1. Welcome to AIOSut

**AIOSut** (*AI-based Optimisation Tool for Sustainable Urban Planning*) is a visual decision-support prototype funded by the Research Council of Finland. It allows urban planners and decision-makers to explore simulated transport scenarios, compare current conditions against AI-optimised alternatives, and inspect how planning priorities affect traffic performance, road noise, and air quality—without needing any programming or AI background.

### Key Concepts

Before exploring the interface, it helps to know three core terms used throughout the tool:

- **Scenario** — A simulated 1-hour snapshot of a city district defined by *Season*, *Time of week*, *Area*, and *Demand*.
- **Baseline vs. Optimized** — *Baseline* shows how the road network behaves before optimisation; *Optimized* shows the network after AI optimisation under your chosen planning priorities.
- **Priorities** — Relative importance weights (from `0` to `1`) balancing competing planning goals, specifically **Traffic** efficiency versus **Air quality**.

> **Prototype Note:** All optimisation scenarios in this version are precomputed from urban traffic (SUMO) and air-quality (Enfuser) simulations so results can be explored immediately in the browser. Some dropdown options and sections (such as live on-demand simulation) are visible as placeholders for upcoming releases.

---

## 2. Interface Overview

AIOSut is organised as a single scrolling page arranged in three main sections from top to bottom:

1. **Project Header** — Displays the application title and a **`Say what?`** button that expands a short project summary and link to the repository.
2. **Simulation Parameters & Priorities** — Controls *which* urban scenario and priority trade-off you are examining.
3. **Results & Filters** — Four objective tabs (**Summary**, **Traffic**, **Air quality**, **Livability**), a context-sensitive **Filters** bar, and interactive maps and charts.

![AIOSut main header, simulation parameters, priority sliders, and results tabs for Vihdintie](images/01_header_and_parameters.png)

### Built-in Help Buttons

Every major section includes a grey help button on the right-hand side. Clicking a button toggles a brief plain-language explanation card right beneath the heading:

| Button | Section | What it explains |
| --- | --- | --- |
| **`Say what?`** | Top Header | Overview of the AIOSut research project and goals. |
| **`What do these do?`** | Simulation parameters | Meaning of Season, Time of week, Area, Demand, and Priorities. |
| **`Explain, please!`** | Results | Difference between the *Summary* tab and individual objective tabs. |
| **`Hold on a minute!`** | Filters | How *Situation*, *Variable*, *Temporal resolution*, and *Temporal aggregation* work. |

---

## 3. Step 1: Configuring a Scenario

Use the **Simulation parameters** section at the top of the page to choose the city scenario you want to analyse.

### Scenario Dropdowns

| Parameter | Purpose | Available in Current Prototype |
| --- | --- | --- |
| **Season** | Sets seasonal weather and travel conditions. | **Autumn (Sept-Oct)** *(Spring, Summer, and Winter are greyed out)* |
| **Time of week** | Selects typical commuting vs. leisure travel patterns. | **Weekday** *(Weekend is greyed out)* |
| **Area** | Chooses the Helsinki study district to inspect. | **Vihdintie** (default) and **Kamppi** *(Arabia and Jätkäsaari are greyed out)* |
| **Demand** | Scales total travel volume (*Low* = −20%, *Regular* = historical projection, *High* = +20%). | **Regular** *(Low and High are greyed out)* |

### Setting Optimisation Priorities

Below the dropdowns, the **Priorities** sliders control the trade-off between **Traffic** and **Air quality** for *Optimized* results:

- The two sliders are **coupled** and always sum to **1.0** (`0`, `0.3`, `0.5`, `0.7`, `1`). Moving **Traffic** automatically moves **Air quality** to the complementary value (for example, `Traffic = 0.3` sets `Air quality = 0.7`).
- **Dark labels** indicate precomputed priority combinations available for the selected area. **Greyed-out labels** indicate combinations that do not yet have precomputed data; if you click a greyed-out value, the slider automatically snaps to the nearest available weight.

#### Optional Livability Priority Slider

When the tool is launched with the Livability indicator display enabled, a third **read-only** slider for **Livability** appears underneath *Air quality*:

![Priorities section showing the read-only Livability slider synchronized with Air quality](images/02_priorities_show_liv.png)

In the current version, livability is derived directly from the Air Quality indicator, so the Livability slider mirrors the Air quality value automatically. Hovering over the **`?`** icon next to *Livability* displays this explanation.

### Why the `Simulate` Button is Disabled

Beneath the priority sliders sits a grey **`Simulate`** button accompanied by a **`?`** help icon. Because optimisation outputs are currently precomputed, clicking *Simulate* is not required—simply choose your scenario and priority weights, then proceed directly to the **Results** tabs below. Hovering over the **`?`** icon confirms that interactive on-demand simulation is planned for a future release.

---

## 4. Step 2: Exploring Results by Tab

The **Results** section is divided into four tabs: **Summary**, **Traffic**, **Air quality**, and **Livability**. Clicking any tab loads its view automatically; a blurred loading spinner appears briefly while data is prepared.

---

### 4.1 Summary Tab

The **Summary** tab provides a high-level **"before vs. after"** comparison between the **Baseline** and **Optimized** situations across the entire simulated hour for your chosen area and priorities. No extra filter selections are required.

![Summary tab comparing Baseline and Optimized outcomes for Vihdintie](images/03_summary_tab.png)

The tab displays three grouped horizontal bar charts:

1. **Mobility mode distribution** (`# of vehicles`) — Compares total simulated vehicle trips per mobility mode between *Baseline* and *Optimized*.
2. **Average travel time** (`seconds`) — Compares the mean duration of completed trips per mobility mode. Shorter bars indicate faster journeys.
3. **Respirable particles** (`µg`) — Compares total network-wide particulate emissions (`PMx`) across the simulated hour. Shorter bars indicate lower emissions.

> **Note:** The *"Summary WIP!"* label at the top indicates that additional high-level indicators (such as livability KPIs and expanded mode breakdowns) are planned for upcoming iterations. In the current Vihdintie dataset, simulated passenger vehicles appear under the label `DEFAULT_VEHTYPE`; multi-mode datasets display separate bars and lines for each transport mode.

---

### 4.2 Traffic Tab

The **Traffic** tab lets you inspect traffic volumes, speeds, travel delays, and road noise in detail. Selecting the tab reveals the **Filters** bar above the charts:

- **Situation** — Choose **Baseline** or **Optimized**.
- **Variable** — Choose one of five traffic indicators (see table below).
- **Temporal resolution** — Controls how finely the 1-hour simulation is binned over time:
    - **Minutes** (60 bins, 1-minute intervals)
    - **Quarters** (4 bins, 15-minute intervals)
    - **Half an hours** (2 bins, 30-minute intervals)
    - **Hours** (1 bin, full 60-minute interval)
- **Temporal aggregation** — Controls how data inside each time bin is combined: **Average** (mean) or **Sum** (total).
- **`Visualize` button** — After changing any filter dropdown (or changing the scenario parameters above), click **`Visualize`** to update the maps and charts.

> **Tip:** When **Travel time** or **Lost time** is selected, the *Temporal resolution* and *Temporal aggregation* dropdowns disappear automatically because trip durations are summarised across the entire simulation hour rather than minute-by-minute.

#### Available Traffic Variables

| Variable | Unit | Visualisations Shown | Aggregation Notes |
| --- | --- | --- | --- |
| **Mobility flow** | `# of vehicles` | Animated density heatmap + Time-series chart | Supports both *Average* and *Sum*. |
| **Speed** | `m/s` | Animated density heatmap + Per-mode average bar chart + Time-series chart | Speed is always averaged over time (never summed). |
| **Travel time** | `seconds` | Trip distribution histogram + Per-mode average bar chart | Whole-simulation trip summary; excludes undeparted trips. |
| **Lost time** | `seconds` | Trip distribution histogram + Per-mode average bar chart | Delay relative to free-flow speed; whole-simulation summary. |
| **Noise** | `dB` | Animated density heatmap + Per-mode average bar chart + Time-series chart | Computed per road edge using Harmonoise; averaged over time. |

#### Example 1: Mobility Flow (Spatial Map & Time Series)

The **Mobility flow** view highlights where traffic concentrates across the road network at each time step (brighter/warmer colours indicate higher vehicle counts), paired with a time-series chart below tracking active vehicles across the hour:

![Traffic tab showing Filters bar and animated Mobility flow heatmap for Vihdintie](images/04_traffic_flow_map.png)

![Mobility mode time-series chart below the Mobility flow heatmap](images/04b_traffic_flow_timeseries.png)

#### Example 2: Travel Time & Lost Time (Trip Distributions)

Selecting **Travel time** or **Lost time** and clicking **`Visualize`** switches to a trip-level view showing:

1. An overlaid **Histogram** illustrating how trip durations (or delays) are distributed across all completed trips—useful for spotting long congestion tails.
2. A horizontal **Average bar chart** summarising the mean duration per mobility mode.

![Traffic tab showing Travel time histogram and per-mode average bar chart](images/05_traffic_travel_time.png)

#### Example 3: Road Noise (and Speed)

Selecting **Noise** (or **Speed**) displays three coordinated visuals: an animated OpenStreetMap density heatmap, a horizontal average bar chart per mobility mode, and a time-series chart over the simulated hour.

![Traffic tab showing Noise heatmap in decibels and per-mode average noise chart](images/06_traffic_noise.png)

> **Note on `Location: Network` and `Reset location`:** Beneath the *Speed*, *Noise*, and road-edge *Air quality* maps, you will see `Location: Network` and a `Reset location` button. These prepare the interface for single-road click-to-drilldown filtering in a future version; currently all charts display network-wide values.

---

### 4.3 Air Quality Tab

The **Air quality** tab examines transport-related air pollution across the study district. Depending on how the AIOSut session is configured, the Air quality tab operates in one of **three spatial display modes**:

1. **Road-edge Emissions (default)** — Shows tailpipe emissions mapped directly onto road segments.
2. **Grid-cell Emissions** — Aggregates road emissions onto a square spatial grid covering the district.
3. **Grid-cell Ambient Concentrations (Enfuser)** — Displays modelled outdoor air pollutant concentrations (`PM2.5`, `PM10`, `NO2`) in `µg/m³` across the spatial grid.

#### Mode A: Road-Edge Emissions (Default View)

In road-edge mode, you can inspect five vehicle emission pollutants: **Carbon monoxide** (`mg`), **Carbon dioxide** (`mg`), **Hydrocarbon** (`mg`), **Nitrogen oxides** (`mg`), and **Respirable particles** (`µg`). *(Fine particles is disabled in road-edge mode.)*

Clicking **`Visualize`** renders an animated road-network density heatmap followed by a per-mode average bar chart and a mobility time-series chart:

![Air quality tab in road-edge mode showing Nitrogen oxides heatmap for Vihdintie](images/07_aq_edge_map.png)

![Per-mode average bar chart and time series below the road-edge Air quality map](images/07b_aq_edge_charts.png)

#### Mode B: Grid-Cell Emissions

In grid-cell emissions mode, emissions are aggregated into polygon cells covering the Vihdintie district. Each cell is shaded on a **green-to-red scale** (green = lowest emissions, yellow = moderate, red = highest), accompanied by a **fixed color legend** to the right of the map so colours remain directly comparable as you scrub through time:

![Air quality tab in grid-cell emissions mode showing Nitrogen oxides over Vihdintie](images/08_aq_cell_emissions.png)

#### Mode C: Grid-Cell Ambient Concentrations (Enfuser)

In concentration mode, the Air quality tab displays precomputed **Enfuser** ambient concentration layers across the same spatial grid in **µg/m³**:

- **PM2.5 (Fine particles)** — `µg/m³`
- **PM10 (Respirable particles)** — `µg/m³`
- **NO2 (Nitrogen oxides)** — `µg/m³`

![Air quality tab in Enfuser concentration mode showing PM2.5 concentrations in µg/m³ for Vihdintie](images/09_aq_cell_concentration.png)

> **Important:** Because pollutant concentrations cannot meaningfully be summed across minutes, **Temporal aggregation** is automatically locked to **Average** in concentration mode. If a selected situation (for instance, *Optimized*) does not have a concentration file available yet, AIOSut displays a red notice beneath the *Visualize* button rather than an empty chart.

---

### 4.4 Livability Tab

The **Livability** tab displays livability indicators (such as residential relocation rate).

<!-- ![Livability tab showing the current work-in-progress state](images/10_livability_tab.png) -->

---

## 5. Working with Interactive Maps & Charts

Every map and chart in AIOSut is interactive (powered by Plotly):

- **Animate over time** — Click the **Play (`▶`)** button beneath any heatmap to watch traffic, noise, or air quality evolve across the simulated hour, or click **Pause (`❚❚`)** to stop. Drag the **Time (in minutes)** slider to jump directly to a specific minute, quarter, or half-hour.
- **Inspect exact values** — Hover your cursor over any road segment, grid cell, bar, histogram bin, or line point to read exact numerical values and units.
- **Zoom and pan** — Scroll with your mouse wheel to zoom in/out on maps, click and drag to pan across the district, or drag a rectangle on bar/line charts to zoom into a specific range. Double-click any chart to reset the view.
- **Filter chart series** — Click an item in a chart's legend to hide or show that series (for example, comparing only *Baseline* or a single mobility mode).
- **Export for reports** — Hover near the top-right corner of any map or chart and click the **camera icon (`Download plot as a png`)** to save a high-resolution image for slides or planning memos.

> **Tip for Grid-Cell Maps:** At 1-minute temporal resolution, clicking **Play (`▶`)** steps smoothly through every third minute (plus the final minute) for responsive playback, while dragging the slider lets you inspect any individual minute directly.

---

## 6. Quick Reference & Glossary

### Variables, Units & Aggregation Summary

| Tab | Variable | Unit | Temporal Aggregation Behaviour |
| --- | --- | --- | --- |
| **Summary** | Mobility mode distribution | `# of vehicles` | Total trips across the 1-hour simulation |
| **Summary** | Average travel time | `seconds` | Mean duration across completed trips |
| **Summary** | Respirable particles | `µg` | Total network emissions across the hour |
| **Traffic** | Mobility flow | `# of vehicles` | Supports *Average* or *Sum* |
| **Traffic** | Speed | `m/s` | Always averaged |
| **Traffic** | Travel time | `seconds` | Whole-hour trip distribution & mean |
| **Traffic** | Lost time | `seconds` | Whole-hour delay distribution & mean |
| **Traffic** | Noise | `dB` | Always averaged (Harmonoise) |
| **Air quality (Edge / Cell)** | Carbon monoxide | `mg` | Supports *Average* or *Sum* |
| **Air quality (Edge / Cell)** | Carbon dioxide | `mg` | Supports *Average* or *Sum* |
| **Air quality (Edge / Cell)** | Hydrocarbon | `mg` | Supports *Average* or *Sum* |
| **Air quality (Edge / Cell)** | Nitrogen oxides | `mg` | Supports *Average* or *Sum* |
| **Air quality (Edge / Cell)** | Respirable particles | `µg` | Supports *Average* or *Sum* |
| **Air quality (Concentration)** | PM2.5 (Fine particles) | `µg/m³` | Locked to *Average* |
| **Air quality (Concentration)** | PM10 (Respirable particles) | `µg/m³` | Locked to *Average* |
| **Air quality (Concentration)** | NO2 (Nitrogen oxides) | `µg/m³` | Locked to *Average* |

### Appendix: Launch Modes (For Local Use)

If you are starting AIOSut locally from a terminal in the project folder, choose the launch command matching the air-quality view you want to demonstrate:

| Mode | Command | What It Enables |
| --- | --- | --- |
| **Road-edge view (default)** | `python -m new_app --edge` | Road-segment heatmaps for Traffic and Air quality emissions. |
| **Grid-cell emissions** | `python -m new_app --cell` | Polygon grid-cell choropleth maps for Air quality emissions. |
| **Grid-cell concentrations** | `python -m new_app --cell --concentration` | Enfuser ambient concentration maps (`PM2.5`, `PM10`, `NO2` in `µg/m³`). |
| **Show Livability slider** | Add `--show-liv` to any command above | Displays the read-only *Livability* priority slider synced to Air quality. |

Once started, open the local URL printed in the terminal (typically `http://127.0.0.1:8050/`) in your web browser.

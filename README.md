# CISC7204 Class F Team 03 - Final Project Archive

## Submission identity

- Individual submitter: **MA LEKAI / MC661324**
- This is MA LEKAI's submission copy of the shared team archive.

- Course: CISC7204 Data Science and Data Visualization
- Academic year: 2026/2027, Semester 1
- Class: F
- Team: 03
- Project: Macao Tourism Recovery and Economic Performance, 2000-2024
- Deadline: 2026DEC05, 11:00 pm

## Public GitHub repository

Public course repository: https://github.com/Ma-Le-Kai/CISC7204-mc661324-2026GitHub

Project components are uploaded directly to the root of this course repository.

`https://github.com/Ma-Le-Kai/CISC7204-mc661324-2026GitHub`

The repository should contain the same files as this archive. See `UPLOAD_TO_GITHUB.md` for a short upload procedure.

## Project overview

This project studies whether international overnight tourist arrivals track Macao's real GDP per capita between 2000 and 2024. The analysis is descriptive and observational. It compares three questions:

- RQ1: Are tourist arrivals and real GDP per capita associated in levels, both across the full sample and before the pandemic?
- RQ2: Is the association weaker when annual growth rates are used to reduce the influence of the shared level trend?
- RQ3: By 2024, how far have arrivals and real GDP per capita recovered relative to their 2019 levels?

The analysis deliberately avoids causal and forecast claims. The main point is that tourism and economic performance share a long-run path, but arrivals alone do not track year-to-year output closely enough to be treated as a single indicator of the other.

## Data

The complete analytic sample is:

- `data/macao_tourism_gdp_clean.csv` - 25 annual observations, 2000-2024.
- `data/source_extracts/arrivals_un_tourism_owid_2000_2024.csv` - full arrivals extract used in the analysis.
- `data/source_extracts/gdp_per_capita_world_bank_2000_2024.csv` - full GDP per capita extract used in the analysis.

Definitions:

- Arrivals: UN Tourism overnight tourist trips via Our World in Data. Repeat visits count; same-day visitors are excluded.
- GDP per capita: World Bank indicator `NY.GDP.PCAP.PP.KD`, real GDP per capita at purchasing power parity in constant 2021 international dollars.
- Unit of analysis: one Macao observation per calendar year.
- Coverage: 25 complete observations from 2000 through 2024.

See `data/DATA_SOURCES.md` and `CODEBOOK.md` for source URLs, units, transformations, and validation rules.

## Key results

| Analysis | n | Pearson r | Spearman rho |
| --- | ---: | ---: | ---: |
| Full-sample levels | 25 | 0.819 | 0.834 |
| Pre-pandemic levels | 20 | 0.811 | 0.820 |
| Full-sample annual growth | 24 | 0.795 | 0.751 |
| Pre-pandemic annual growth | 19 | 0.559 | 0.567 |

The log-log slope is 0.536. A 10% higher arrivals level is associated with approximately 5.2% higher real GDP per capita over the period.

Pandemic and recovery comparisons:

- Arrivals fell by 84.9% from 2019 to 2020; real GDP per capita fell by 55.3%.
- In 2024, arrivals reached 86.1% of their 2019 level.
- In 2024, real GDP per capita reached 83.7% of its 2019 level.
- The recovery gap is 2.4 percentage points.

These estimates are descriptive. They do not identify a causal tourism effect.

## Repository structure

```text
cisc7204-Class_F-Team_03-FinalProjectArchive/
├── README.md
├── CODEBOOK.md
├── requirements.txt
├── SUBMISSION_CHECKLIST.md
├── UPLOAD_TO_GITHUB.md
├── data/
│   ├── macao_tourism_gdp_clean.csv
│   ├── DATA_SOURCES.md
│   └── source_extracts/
├── notebooks/
│   └── CISC7204_Team03_Macao_Tourism_GDP_Analysis.ipynb
├── code/
│   └── analysis.py
├── results/
│   ├── correlation_results.json
│   ├── summary_stats.json
│   └── analysis_summary.csv
├── visuals/
│   ├── fig1_index_and_scatter.png
│   ├── fig2_yoy_growth.png
│   ├── fig3_recovery_2024_vs_2019.png
│   ├── fig4_correlation_comparison.png
│   └── original project figure copies
├── project_docs/
│   ├── proposal/
│   ├── work_plan/
│   ├── meeting_minutes/
│   ├── team_roles/
│   ├── feasibility/
│   └── report/
└── presentation/
    ├── cisc7204-Class_F-Team_03-FinalPPT.pptx
    ├── cisc7204-Class_F-Team_03-MC661324-FinalStory.mp4
    ├── cisc7204-Class_F-Team_03-ProjectDemo.mp4
    ├── MA_LEKAI_MC661324_Narration_Transcript.txt
    └── Q&A_for_Presentation_Macao_Tourism_Recovery.pdf
```

## Installation and test-run guide

### Requirements

- Python 3.10 or later
- `pip`
- Jupyter Notebook or JupyterLab

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter notebook notebooks/CISC7204_Team03_Macao_Tourism_GDP_Analysis.ipynb
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter notebook notebooks/CISC7204_Team03_Macao_Tourism_GDP_Analysis.ipynb
```

### One-command reproducibility check

From the project root:

```powershell
jupyter nbconvert --to notebook --execute notebooks/CISC7204_Team03_Macao_Tourism_GDP_Analysis.ipynb --output CISC7204_Team03_Macao_Tourism_GDP_Analysis_executed.ipynb --ExecutePreprocessor.timeout=120
```

Alternatively, run the standalone analysis script:

```powershell
python code/analysis.py
```

The script regenerates the four analysis figures and the JSON/CSV result files.

## Notebook contents

The executed notebook includes:

1. Data loading and validation.
2. Definition of the 2000-2024 analysis window.
3. Indexed level and growth calculations.
4. Pearson and Spearman correlation estimates with sample sizes.
5. Log-log regression.
6. Recovery comparisons against 2019.
7. Four story-telling visuals.
8. A markdown review of each visual using the five Alberto Cairo questions:
   - How does the visual follow effective visual-design guidelines?
   - Is it truthful?
   - Is it functional?
   - Is it beautiful?
   - Is it insightful?

## Team roles and contributions

| Member | Student ID | Main responsibility |
| --- | --- | --- |
| WANG DI | MC663385 | Coordination, tracking and review |
| QIU QIZU | MC663472 | Analysis notebook, statistics and video |
| MA LEKAI | MC661324 | Source definitions, liaison, slides and introductory-video collaboration |
| ZHAO WEI | MC662692 | Data preparation, dictionary and shared files |
| CHEN LIN | MC659981 | Report integration, presentation and rehearsal planning |
| GUO MIAOYING | MC662701 | Proposal integration, feasibility and charts |

The Zhao student ID follows the proposal, Work Plan 02 and slide roster; the source README contained a conflicting ID. Historical team documents are retained as supplied.

## Presentation and personal materials

- `presentation/cisc7204-Class_F-Team_03-FinalPPT.pptx`: 25-slide team presentation supplied by the user as FinalPPT(1).pptx. Slide 24 keeps the embedded team video and links to the same MP4 in this public project folder.
- `presentation/cisc7204-Class_F-Team_03-MC661324-FinalStory.mp4`: MA LEKAI personal story, 14 min 24 sec.
- `presentation/cisc7204-Class_F-Team_03-MC661324-Demo.mp4`: personal code-and-results demonstration, about 2 min 11 sec.
- `presentation/MA_LEKAI_MC661324_Narration_Transcript.txt`: actual narration text used in the generated personal video.
- The latest user-supplied team ProjectDemo MP4 and shared Q&A document are included. The older introductory MOV is omitted from this submission copy.
- `project_docs/report/cisc7204-Class_F-Team_03-FinalReport.pdf`: 25-page English team final report.
- `code/report_extension.py` and `report_results/`: reproducible supplemental calculations used by the report. Run `python code/report_extension.py` after installing requirements. Bootstrap intervals are exploratory and do not adjust for time dependence.

### Validation scope

The standalone analysis and report extension were previously run successfully on the identical core data and analysis script. The supplied notebook contains execution counts 1-9 and saved outputs without stored errors; a fresh full Jupyter execution has not been verified. The notebook's five-question Markdown evaluations are retained for each of the four figures. Historical source download dates remain inconsistent across supplied documents.

## Citation

Suggested citation:

> Wang Di, Qiu Qizu, Ma Lekai, Zhao Wei, Chen Lin, and Guo Miaoying. (2026). *Macao Tourism Recovery and Economic Performance, 2000-2024* [Final project archive]. CISC7204 Data Science and Data Visualization, University of Macau.

## Limitations

- The annual sample contains only 25 observations, with 20 pre-pandemic levels and 19 pre-pandemic growth observations.
- The series share long-run trends and common shocks.
- Tourist arrivals do not capture visitor spending, gaming revenue, investment, or other economic drivers.
- The recovery period has only two annual observations, so no separate recovery-period correlation is reported.
- No causal effect is identified.

## Data source trail

- UN Tourism via Our World in Data: https://ourworldindata.org/grapher/international-tourist-trips
- World Bank indicator page: https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD?locations=MO
- World Bank API: https://api.worldbank.org/v2/country/MAC/indicator/NY.GDP.PCAP.PP.KD?format=json&per_page=100


## Submission identity and video resources

Submitter: **MA LEKAI (MC661324)**, Class F, Team 03. Team analysis remains a shared project.

- [Public project folder](https://github.com/Ma-Le-Kai/CISC7204-mc661324-2026GitHub)
- [MA LEKAI personal final story, 14 min 24 sec](https://github.com/Ma-Le-Kai/CISC7204-mc661324-2026GitHub/blob/main/cisc7204-Class_F-Team_03-MC661324-FinalStory.mp4)
- [MA LEKAI code-and-results demonstration, 2 min 11 sec](https://github.com/Ma-Le-Kai/CISC7204-mc661324-2026GitHub/blob/main/cisc7204-Class_F-Team_03-MC661324-Demo.mp4)
- [Download demonstration MP4](https://raw.githubusercontent.com/Ma-Le-Kai/CISC7204-mc661324-2026GitHub/main/cisc7204-Class_F-Team_03-MC661324-Demo.mp4)
- Team project video: `presentation/cisc7204-Class_F-Team_03-ProjectDemo.mp4`. This is the user-supplied team video embedded in the team PPT; it is separate from MA LEKAI's personal final story and personal demo.

The personal videos use disclosed synthesized Mandarin narration. The demo presents locally recalculated code and results, not a complete live notebook recording. GitHub links provide public file access/download; streaming preview depends on the viewer.

## Final submission

Submit the ZIP independently on the Class F UMMoodle homepage under your own group by 5 December 2026, 23:00 (Macao time). Public GitHub storage is not a Moodle submission receipt.

## Team project video

[Team video on GitHub](https://github.com/Ma-Le-Kai/CISC7204-mc661324-2026GitHub/blob/main/cisc7204-Class_F-Team_03-ProjectDemo.mp4)

[Download team MP4](https://raw.githubusercontent.com/Ma-Le-Kai/CISC7204-mc661324-2026GitHub/main/cisc7204-Class_F-Team_03-ProjectDemo.mp4)

The report and team slides use the latest files supplied by the user on 30 November 2026. The report is a shared team document; no team author names are replaced by the submitter name.

## Verified public media locations (30 November 2026)

The three MP4 files were found at repository root and their Git blob hashes match this submission copy. The local submission archive retains presentation/ for organization; public video URLs therefore use the repository root, without presentation/ or an additional archive folder.

Updating the local README, notebook and PPT does not automatically replace their remote copies. Re-upload these revised files to update the repository references. A complete fresh notebook execution and individual Moodle submission remain unverified.

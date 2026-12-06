# WMATA Predicted Arrival Time Analysis

DATA 602 – Fall 2026  
Group 2

## 1. Project Overview

This project collects, processes, and analyzes Washington Metropolitan Area Transit Authority (WMATA) rail prediction data.

Prediction data was collected using a Python script scheduled to run every minute with cron on a DigitalOcean server. The collected data was cleaned, validated, and combined with station information for exploratory data analysis.

**Research Question:** How do predicted arrival times vary with distance from Metro Center, rail line, and time of day?

## 2. Intended Uses

- Explore predicted arrival time patterns across rail lines and stations.
- Compare predicted arrival times by time of day and distance from Metro Center.
- Support future transportation data analysis and machine learning applications.
- Provide a reusable dataset for studying public transportation prediction patterns.

## 3. Dataset Overview

- Data source: WMATA Rail Predictions and Station Information APIs
- Collection period used for analysis: November 21–27, 2026 (UTC)
- Scheduled collection frequency: Every minute
- Station codes: 102
- File format: CSV
- Total dataset size: 1.95 GiB (approximately 2.10 GB), measured from local CSV files
- Total CSV files: 14 (10 raw and 4 processed)

| Dataset | Rows | Columns |
| --- | ---: | ---: |
| Combined prediction data | 4,461,051 | 10 |
| Cleaned prediction data | 4,459,850 | 14 |
| Cleaned station data | 102 | 7 |
| Final merged dataset | 4,459,850 | 21 |

The raw data includes prediction records from November 20–28, 2026. Only seven complete UTC days (November 21–27) were used in the final analysis.

The raw and processed datasets are hosted in a private Hugging Face dataset repository.

[Hugging Face Dataset](https://huggingface.co/datasets/DATA602-Fall2026-Group2/WMATA_Dataset)

Access is restricted to authorized organization members.

See [data/README.md](data/README.md) for additional information about the dataset and download instructions.

## 4. Repository Structure

```text
DATA602_Fall2026_Group2/
├── src/
│   ├── common.py
│   ├── collect_wmata.py
│   ├── collect_stations.py
│   ├── data_intergration.py
│   └── download_data.py
├── notebooks/
│   ├── Initial_data_inspection.ipynb
│   ├── Data_Cleaning.ipynb
│   ├── Station_Data_Preparation.ipynb
│   ├── Data_Merging.ipynb
│   └── WMATA_Data_Analysis.ipynb
├── data/
│   ├── raw/
│   ├── processed/
│   ├── metadata/
│   │   └── metadata.md
│   └── README.md
├── output/
│   └── figures/
├── Data_Dictionary.md
├── Datasheet.md
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

The raw and processed CSV files are not included in the GitHub repository due to their file sizes. Their directories are populated when the datasets are downloaded.

## 5. Software Requirements

- Python 3
- Jupyter Notebook or VS Code with Jupyter support
- pandas
- requests
- python-dotenv
- numpy
- matplotlib
- huggingface_hub

SQLite is used for initial data inspection through Python's built-in `sqlite3` library.

Python package dependencies are listed in `requirements.txt`.

## 6. Setup Instructions

### 6.1 Clone the Repository

```bash
git clone https://github.com/duckwookwon/DATA602_Fall2026_Group2.git
cd DATA602_Fall2026_Group2
```

### 6.2 Install Dependencies

```bash
pip install -r requirements.txt
```

If Jupyter Notebook is not already installed:

```bash
pip install notebook
```

### 6.3 Hugging Face Authentication

Log in to Hugging Face using an account with access to the private dataset repository.

```bash
hf auth login
```

Use a personal access token with permission to read the dataset.

### 6.4 Download the Dataset

```bash
python src/download_data.py
```

The script downloads the CSV files into the `data/raw/` and `data/processed/` directories.

## 7. Pipeline Execution

### 7.1 Data Collection (Optional)

To collect new data, obtain a WMATA API key and create a `.env` file in the project root using `.env.example` as a template.

```text
WMATA_API_KEY=your_api_key
```

Run the collection scripts:

```bash
python src/collect_wmata.py
python src/collect_stations.py
```

During the original collection period, `collect_wmata.py` was scheduled to run every minute using cron on a DigitalOcean server.

These commands collect new data rather than reproduce the original historical observations. To reproduce the original analysis, use the raw data downloaded from Hugging Face and proceed to Section 7.2.

### 7.2 Data Integration

From the project root directory, run:

```bash
python src/data_intergration.py
```

This script combines the seven daily prediction CSV files into `data/processed/wmata_7day_combined.csv`.

### 7.3 Data Processing and Analysis

Open the notebooks from the `notebooks/` directory and execute all cells in the following order.

| Order | Notebook | Purpose |
| --- | --- | --- |
| 1 | Initial_data_inspection.ipynb | Initial data inspection using SQLite and Pandas |
| 2 | Data_Cleaning.ipynb | Data cleaning, duplicate removal, and validation |
| 3 | Station_Data_Preparation.ipynb | Station data preparation and distance calculation |
| 4 | Data_Merging.ipynb | Integration of prediction and station data |
| 5 | WMATA_Data_Analysis.ipynb | Exploratory data analysis and visualization |

To launch Jupyter Notebook from the project root:

```bash
cd notebooks
jupyter notebook
```

The processed datasets are saved in `data/processed/`, and the analysis figures are saved in `output/figures/`.

## 8. Key Findings

- Predicted arrival times varied across rail lines and time periods.
- The Red Line had the lowest average minimum numeric prediction, while the Silver Line had the highest.
- Predicted arrival times were generally higher in the early morning.
- The relationship between distance from Metro Center and predicted arrival times varied by rail line.
- A total of 1,201 exact duplicate prediction records were removed during data cleaning.
- All cleaned prediction records were successfully matched with station metadata.

## 9. Known Limitations

- The dataset contains predicted arrival times rather than actual train arrival times or passenger waiting times.
- Individual trains cannot be tracked reliably because the prediction data does not contain a unique train identifier.
- Prediction records were available for 96.41% of the minutes in the seven-day collection period.
- Some fields contain missing values, particularly destination codes.
- The collection period includes Thanksgiving and may not represent typical year-round service patterns.

## 10. Documentation

- [Data Access Instructions](data/README.md)
- [Data Dictionary](Data_Dictionary.md)
- [Dataset Metadata](data/metadata/metadata.md)
- [Dataset Datasheet](Datasheet.md)
- [Analysis Figures](output/figures/)

## 11. References

### Data Sources

- WMATA Developer Portal: https://developer.wmata.com/
- WMATA Rail Predictions API: https://api.wmata.com/StationPrediction.svc/json/GetPrediction/All
- WMATA Station Information API: https://api.wmata.com/Rail.svc/json/jStations

### Technical References

- Pandas Documentation: https://pandas.pydata.org/docs/
- Python SQLite Documentation: https://docs.python.org/3/library/sqlite3.html
- Haversine Formula: https://www.movable-type.co.uk/scripts/latlong.html
- NumPy Mathematical Functions: https://numpy.org/doc/stable/reference/routines.math.html
- Matplotlib Documentation: https://matplotlib.org/stable/
- Hugging Face Hub Documentation: https://huggingface.co/docs/huggingface_hub/
- Requests Documentation: https://requests.readthedocs.io/
- Python-dotenv Documentation: https://bbc2.github.io/python-dotenv/
- DigitalOcean Documentation: https://docs.digitalocean.com/

## 12. Code Attribution and Reuse

The original versions of `src/common.py` and `src/collect_wmata.py` were written by a former member of the original project team.

After the team was reorganized, Duckwoo Kwon reused these scripts for the revised project rather than developing the data collection code entirely from scratch.

Duckwoo Kwon also developed `src/collect_stations.py` based on the existing structure of `src/collect_wmata.py`.

## 13. Team Contributions

The following table summarizes the primary responsibility for each repository component. Code reuse and AI-generated components are described in Sections 12 and 14.

| File or component | Primary contributor | Contribution |
| --- | --- | --- |
| `src/common.py` | Former team member | Original shared collection utilities, reused in the revised project |
| `src/collect_wmata.py` | Former team member | Original collection script; reused by Duckwoo Kwon for the revised collection pipeline |
| `src/collect_stations.py` | Duckwoo Kwon | Station collection script adapted from the existing prediction collector |
| `src/data_intergration.py` | Duckwoo Kwon | Integration of seven daily prediction files |
| `src/download_data.py` | Duckwoo Kwon | Dataset download setup and testing using primarily AI-generated code |
| `notebooks/Initial_data_inspection.ipynb` | Duckwoo Kwon | Initial data inspection using SQLite and Pandas |
| `notebooks/Data_Cleaning.ipynb` | Duckwoo Kwon | Prediction data cleaning and validation |
| `notebooks/Station_Data_Preparation.ipynb` | Duckwoo Kwon | Station metadata preparation and distance calculation |
| `notebooks/Data_Merging.ipynb` | Junhyung Han | Integration of cleaned prediction and station datasets using a left join, validation of record preservation and station matching, and export of the final merged dataset. |
| `notebooks/WMATA_Data_Analysis.ipynb` | Duckwoo Kwon | Exploratory data analysis and visualization |
| `output/figures/` | Duckwoo Kwon | Analysis figures |
| `Data_Dictionary.md` | Duckwoo Kwon | Dataset schema and field descriptions |
| `data/metadata/metadata.md` | Duckwoo Kwon | Metadata and validation rules |
| `Datasheet.md` | Duckwoo Kwon | Dataset motivation, methodology, and limitations |
| `data/README.md`, `README.md` | Duckwoo Kwon | Documentation preparation with primarily AI-generated drafts |
| 12-hour pilot data collection | Junhyung Han | Executed existing data collection scripts for 12 hours and collected the pilot dataset, which was stored externally rather than in the GitHub repository. |
| `requirements.txt`, `.gitignore`, `.env.example` | Duckwoo Kwon | Dependency and repository configuration updates |
| DigitalOcean and cron | Duckwoo Kwon | Automated prediction data collection setup and operation |
| Hugging Face dataset repository | Duckwoo Kwon | Dataset hosting, access setup, and download testing |

[GitHub Commit History](https://github.com/duckwookwon/DATA602_Fall2026_Group2/commits/main/)

## 14. AI Usage Disclosure

### Duckwoo Kwon

**Tools Used:** OpenAI Codex and ChatGPT.

**Technical Assistance:** AI was mainly used to assist with automated data collection, Hugging Face dataset hosting, Python and SQL syntax, and debugging. As this was my first experience processing large datasets, I also received guidance on SQLite integration with Pandas in `Initial_data_inspection.ipynb` and chunk-based data processing using `chunksize`.

**AI-Generated Components:** The drafts of `README.md` and `data/README.md` were primarily generated by AI using the project information and guidelines I provided. I then reviewed, revised, and rewrote the content to ensure that it accurately reflected our project. `src/download_data.py` was also primarily AI-generated. For other components, AI was mainly used for technical consultation and implementation support.

**Verification:** Scripts and notebooks were executed to verify outputs, dataset dimensions, missing values, and validation results. Documentation was reviewed against the project files and course requirements.

### Junhyung Han

**Tools Used: ChatGPT

**Technical Assistance: AI was used to assist with Pandas syntax, dataset merging, file path configuration, debugging, and data validation.

**AI-Generated Components: The initial code and documentation in notebooks/Data_Merging.ipynb were primarily generated by AI based on the project requirements. I configured the input datasets, executed the notebook, and verified the merging results.

**Verification: The notebook was executed to verify that all 4,459,850 prediction records were preserved after the left join. The merging process achieved a 100% station matching rate with zero unmatched records. The final merged dataset contained 4,459,850 rows and 21 columns and was successfully exported as wmata_7day_merged.csv.

## 15. Future Work

Due to time constraints, the current project focused on data collection, processing, validation, and exploratory data analysis. Several additional analyses were considered but were not included in the final version.

### 15.1 Extended Exploratory Data Analysis

- **Daily Prediction Analysis:** Compare prediction patterns across weekdays, weekends, and Thanksgiving.
- **Station-Level Analysis:** Identify stations with longer or more variable predicted arrival times.
- **Prediction Status by Line:** Compare the proportions of different prediction statuses across rail lines.
- **Distance and Hour Heatmap:** Visualize prediction patterns by distance and time of day.
- **Sensitivity Analysis:** Examine how excluding ARR and BRD observations affects the analysis results.
- **Statistical Analysis:** Further examine the relationships between distance, rail lines, time of day, and predicted arrival times.

### 15.2 Machine Learning

The curated dataset can be used to develop machine learning models for forecasting future WMATA arrival predictions.

Potential directions include:

- Selecting relevant features such as station, rail line, distance, and time of day.
- Developing Linear Regression and Random Forest Regression models.
- Splitting the data chronologically into training and testing datasets.
- Comparing model performance and prediction errors.
- Identifying which features contribute most to the predictions.

These models would predict future API-reported arrival predictions rather than actual train arrival times. The limited seven-day collection period should be considered when interpreting the results.

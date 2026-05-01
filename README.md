# Wildfire Pattern Analysis

This project analyzes wildfire activity using NASA FIRMS MODIS active fire data. The data was first organized into a simple data warehouse structure, then analyzed using Python to find basic wildfire patterns.

## Project Structure

The analysis uses four CSV tables:

- `Fire_info.csv`
- `Location.csv`
- `Time.csv`
- `Satellite.csv`

These tables are joined in the notebook using their warehouse keys. The final joined dataset is used for visual analysis.

## Analysis Included

The notebook includes:

- Fire frequency by month
- Top countries by average Fire Radiative Power (FRP)
- Distribution of FRP values
- Average brightness comparison for day and night detections
- Correlation analysis between brightness, FRP, and confidence

## Files

- `Pagal_panti.ipynb` - main Jupyter notebook
- `wildfire_deliverable2_report.tex` - LaTeX report
- `README.md` - project overview
- `requirements.txt` - Python dependencies

Generated plot images may include:

- `fire_frequency_bymonth.png`
- `top_10_countries_byavgfrp.png`
- `distrubution_of_frp.png`
- `average_brightness_daynight.png`
- `correlation_heatmap.png`

## How to Run

1. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

2. Open the notebook:

```bash
jupyter notebook Pagal_panti.ipynb
```

3. Update the dataset path in the notebook if needed:

```python
BASE_PATH = r"path_to_dataset_folder"
```

4. Run all cells to generate the analysis and plots.

## Notes

The analysis is intentionally lightweight. It uses simple grouping, aggregation, histograms, and correlation instead of heavy machine learning models. This keeps the workflow easy to understand and easy to reproduce.

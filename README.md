# AI Startup Evaluator

A Flask demonstration application that uses startup funding and team characteristics to generate a model score and a summary report. The application uses a Random Forest classifier when training succeeds and a rule-based fallback otherwise.

## Features

- Analyze funding rounds, total funding, team size, founder count, investor count, and company age.
- Display a score, classification, contributing factors, and a text report.
- Expose prediction and health-check endpoints.
- Provide a browser interface built with HTML, CSS, and JavaScript.

## Model and data

The training pipeline uses pandas, StandardScaler, and a Random Forest classifier with 100 trees. It splits the dataset into 80% training and 20% test data with a fixed random seed.

The existing project documentation describes the dataset as synthetic. Scores demonstrate the application's modeling workflow; they are not validated estimates of real-world startup outcomes. No independently reproduced accuracy or runtime benchmarks are provided here.

If the dataset is unavailable or training fails, the application uses rule-based scoring. Check `/api/health` or the response's `model_info` field to identify the active mode.

## Run locally

```bash
git clone https://github.com/VENKATESH7569/AI_Startup_Evaluator.git
cd AI_Startup_Evaluator
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

Install dependencies and start the application:

```bash
pip install -r requirements.txt
python app.py
```

Open [localhost:5000](http://localhost:5000).

### Dataset configuration

Place `startup_success_dataset.csv` in the project root. The current `app.py` also contains an absolute local path in its `pd.read_csv` call. Update that path to your dataset location before expecting model training to succeed; otherwise, training can fall back to rule-based scoring.

Required training columns include:

```text
funding_rounds, funding_total_usd, number_of_members,
number_of_founders, number_of_invested_VCs, year, month, success
```

## API

### Predict

`POST /api/predict`

Send a JSON object with a `startup` field containing 36 comma-separated numeric values. The current parser reads funding rounds at index 1, total funding at 2, team size at 3, founders at 4, investor count at 31, and founding year, month, and day at 33–35.

```json
{
  "startup": "0,3,5500000,22,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,2022,7,19"
}
```

Responses include the score, classification, factors, metrics, report, and active model information. The example is an input-format illustration, not a verified prediction benchmark.

### Health check

`GET /api/health`

Returns application status, model mode (`trained` or `basic`), and whether the dataset exists in the working directory.

## Current limitations

- The dataset is described as synthetic, and real-world predictive performance has not been established.
- Training depends on a machine-specific dataset path.
- Input is positional and requires correctly formatted numeric values.
- The local entry point enables Flask debug mode; deployment requires separate configuration.

## Technology

Python, Flask, Flask-CORS, pandas, scikit-learn, HTML, CSS, and JavaScript.

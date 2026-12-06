
# TASK 5: Token Economics – Cost and Rate-Limit Budgeting

## 1. Task Overview

This task focuses on building a Python-based Token Economics Budget Planner to estimate token consumption, API costs, and rate-limit requirements of an LLM-powered application before development.

The tool calculates input tokens, output tokens, total daily token usage, estimated daily and monthly API costs, and checks whether expected traffic satisfies configured Requests Per Minute (RPM) and Tokens Per Minute (TPM) limits.

It also applies a configurable safety margin and validates daily and monthly budget thresholds to generate a final recommendation.

## 2. Task Objectives

- Understand input tokens, output tokens, RPM, and TPM.
- Estimate daily and monthly token consumption.
- Calculate API costs using configurable token prices.
- Check RPM and TPM capacity limits.
- Apply safety margins to expected traffic.
- Validate daily and monthly spending budgets.
- Generate a cost and capacity report.
- Perform automated testing using Python.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| python-dotenv | Load environment variables |
| unittest | Automated testing |
| VS Code / Google Colab | Development environment |
| Git and GitHub | Version control |

## 4. Task Structure

```text
TokenEconomics/
│
├── budget.py
├── test_budget.py
├── .env
├── requirements.txt
└── README.md
```

### File Description

- `budget.py` – Main program for token usage and cost calculations.
- `test_budget.py` – Contains automated test cases.
- `.env` – Stores configuration values.
- `requirements.txt` – Contains project dependencies.
- `README.md` – Task documentation.

## 5. Key Features

### Token Consumption Estimation
- Input tokens per day.
- Output tokens per day.
- Total tokens per day.

### API Cost Calculation
- Estimated daily API cost.
- Estimated monthly API cost (30 days).

### Rate-Limit Validation
- Requests Per Minute (RPM).
- Tokens Per Minute (TPM).

### Safety Margin
Applies a configurable percentage to account for traffic spikes, estimation errors, and additional workloads.

### Budget Validation
Checks whether estimated API costs remain within configured daily and monthly budgets.

### Automated Testing
Uses Python's unittest framework to verify cost calculations, capacity limits, and budget violations.

## 6. Configuration

The task uses a `.env` file to configure planning assumptions.

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20

REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300

PEAK_REQUESTS_PER_MINUTE=30

RPM_LIMIT=60
TPM_LIMIT=100000

MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2

SAFETY_MARGIN_PERCENT=20
```

**Note:** These are illustrative values. Actual model pricing and provider quotas should be configured before deployment.

## 7. Calculation Formulas

**Input Tokens Per Day**

```text
Requests Per Day × Average Input Tokens
```

**Output Tokens Per Day**

```text
Requests Per Day × Average Output Tokens
```

**Total Tokens Per Day**

```text
Input Tokens + Output Tokens
```

**Daily API Cost**

```text
[(Input Tokens × Input Price)
+ (Output Tokens × Output Price)] / 1,000,000
```

**Monthly API Cost**

```text
Daily Cost × 30
```

**Peak TPM**

```text
Peak Requests Per Minute ×
(Average Input Tokens + Average Output Tokens)
```

## 8. Execution Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables

Create a `.env` file and enter the required token prices, usage assumptions, rate limits, and budget thresholds.

### Step 3: Execute the Task

```bash
python budget.py
```

### Step 4: Run Automated Tests

```bash
python -m unittest test_budget.py
```

## 9. Sample Output

```text
TOKEN ECONOMICS REPORT
-----------------------------------
Input tokens/day: 2,400,000
Output tokens/day: 600,000
Total tokens/day: 3,000,000

Estimated daily cost: $1.4400
Estimated monthly cost: $43.20

Peak RPM with margin: 36.0
Peak TPM with margin: 54000

CHECKS
RPM capacity: PASS
TPM capacity: PASS
Daily budget: PASS
Monthly budget: PASS

Recommendation:
WITHIN configured planning limits.
```

## 10. Automated Testing

The task includes four test cases:

| Test Case | Description |
|---|---|
| `test_cost_estimate` | Verifies daily and monthly cost calculations |
| `test_capacity_passes` | Checks RPM and TPM capacity |
| `test_rpm_limit_fails` | Checks RPM limit violations |
| `test_monthly_budget_fails` | Checks monthly budget violations |

**Expected Result:** All four automated tests should pass.

## 11. What-If Analysis

| Scenario | Expected Effect |
|---|---|
| More users | Increases daily and monthly costs |
| Longer context | Increases input token consumption |
| Longer answers | Increases output token consumption |
| Traffic spike | Increases RPM and TPM requirements |
| Higher-priced model | Increases API costs |
| Reduce prompt size | Reduces input token consumption |
| Cache repeated content | Reduces repeated model calls and token usage |

## 12. Expected Outcome

The task produces a reusable Python-based budgeting tool that helps developers:

- Predict LLM token consumption.
- Estimate API expenses before implementation.
- Evaluate provider rate-limit capacity.
- Identify budget violations.
- Make informed go/no-go decisions before building an LLM-powered feature.

## 13. Future Enhancements

- Integration with actual LLM tokenizers.
- Support for multiple LLM providers.
- Interactive Streamlit dashboard.
- Graphical token usage and cost visualization.
- Export reports to CSV and PDF.
- Historical usage tracking.

## 14. Author

**Salman**

## 15. License

This task is developed for educational and academic purposes.

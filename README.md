# Smart Travel Budget Planner

**Lab 4 – Semantic Kernel Service Wrapper with Function Chains**  
**Student:** Olivia Michael  
**Course:** B.Sc. Data Science – Third Year

## 1. Problem statement
Travellers may record hotel, food, transport, sightseeing, shopping and other costs but need help checking whether they stayed within budget. This project automates loading, validation, calculations and report generation.

## 2. Objectives
- Load reproducible sample expense data.
- Validate required columns and handle invalid amounts transparently.
- Calculate total and category-wise expenses, highest-cost category and budget balance.
- Register native Python functions as a Semantic Kernel plugin.
- Invoke the registered functions through a service wrapper and pass real outputs between stages.
- Test valid, missing, negative, non-numeric and unexpected inputs.

## 3. Tools and dependencies
- Python
- Microsoft Semantic Kernel 1.47.0
- Pandas 2.2.3

No LLM, paid API key or Azure service is configured or required. The project demonstrates native Semantic Kernel plugin registration and invocation.

## 4. Repository structure
```text
Lab04-SemanticKernel-FunctionChains/
├── main.py
├── service_wrapper.py
├── plugins/
│   ├── __init__.py
│   └── travel_budget_plugin.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/sample_expenses.json
├── outputs/sample_report.txt
├── screenshots/
├── tests/test_travel_budget.py
└── reflection.md
```

## 5. Setup and execution
Use Python 3.10 or newer in a virtual environment. From the repository root, run:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

The program reads `data/sample_expenses.json`, registers the plugin, runs the four-stage chain and writes `outputs/sample_report.txt`.

## 6. Function and chain architecture
The workflow is:

```text
JSON expense data → load_expenses → validate_expenses → calculate_budget → generate_report
```

| Function | Purpose |
|---|---|
| `load_expenses` | Parses and loads expense records from JSON. |
| `validate_expenses` | Checks required fields and amounts; records issues. |
| `calculate_budget` | Uses Pandas to calculate totals, category totals and budget status. |
| `generate_report` | Creates a readable text report. |

The decorated functions are in `plugins/travel_budget_plugin.py`. `service_wrapper.py` invokes each registered function through `kernel.invoke` and passes each actual result to the next stage. `main.py` is the runnable entry point.

## 7. Sample data and output
The included fictional dataset contains seven expenses. With a budget of Rs. 10,000, the expected total is Rs. 9,050 and the remaining balance is Rs. 950. Hotel is the highest-cost category. The program generates the detailed report at `outputs/sample_report.txt`.

## 8. Validation and tests
The workflow checks empty or malformed input, missing required columns, missing amounts, non-numeric amounts, negative amounts, blank categories, unknown categories and invalid budgets. Invalid amounts are excluded and logged; a blank category is changed to `Other`; an unknown category is retained and flagged.

Run automated tests with:
```bash
python -m unittest discover -s tests -v
```

## 9. Screenshots
Add your own screenshots to `screenshots/`: plugin registration, intermediate chain stages, final report, and test results. Do not add placeholder or fabricated screenshots.

## 10. Learning outcomes
This project demonstrates how to organize Python functions as a Semantic Kernel plugin, register them with a Kernel, invoke them through a service wrapper, pass outputs between functions, validate data and generate a repeatable report.

## 11. Limitations and future improvements
The sample data is small and fictional. The workflow uses deterministic rules rather than an LLM. Future improvements could include CSV/PDF export, charts, currency conversion, duplicate detection, anomaly detection and a user interface.

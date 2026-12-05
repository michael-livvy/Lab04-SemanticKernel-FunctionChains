"""Run the Smart Travel Budget Planner from the command line."""
import asyncio
import json
from pathlib import Path
from semantic_kernel import Kernel
from plugins.travel_budget_plugin import TravelBudgetPlugin
from service_wrapper import TravelBudgetService

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sample_expenses.json"
OUTPUT_DIR = BASE_DIR / "outputs"


async def main():
    records = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    kernel = Kernel()
    plugin = kernel.add_plugin(plugin=TravelBudgetPlugin(), plugin_name="travel_budget")
    print("Registered plugin:", plugin.name)
    print("Registered functions:", list(plugin.functions.keys()))

    service = TravelBudgetService(kernel)
    result = await service.run_chain(records, budget=10000, show_steps=True)

    OUTPUT_DIR.mkdir(exist_ok=True)
    report_path = OUTPUT_DIR / "sample_report.txt"
    report_path.write_text(result["report"] + "\n", encoding="utf-8")
    print(f"\nReport saved to: {report_path}")


if __name__ == "__main__":
    asyncio.run(main())

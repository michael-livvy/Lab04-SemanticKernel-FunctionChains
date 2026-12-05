"""Service wrapper that invokes each registered Semantic Kernel function."""
import json


class TravelBudgetService:
    def __init__(self, kernel, plugin_name="travel_budget"):
        self.kernel = kernel
        self.plugin_name = plugin_name

    async def invoke(self, function_name, **kwargs):
        result = await self.kernel.invoke(
            plugin_name=self.plugin_name, function_name=function_name, **kwargs
        )
        if result is None:
            raise RuntimeError(f"No result returned by {function_name}")
        return result.value if isinstance(result.value, str) else str(result.value)

    async def load(self, records):
        return await self.invoke("load_expenses", records_json=json.dumps(records))

    async def validate(self, loaded_json):
        return await self.invoke("validate_expenses", loaded_json=loaded_json)

    async def calculate(self, cleaned_json, budget):
        return await self.invoke("calculate_budget", cleaned_json=cleaned_json, budget=budget)

    async def report(self, analysis_json):
        return await self.invoke("generate_report", analysis_json=analysis_json)

    async def run_chain(self, records, budget, show_steps=True):
        loaded = await self.load(records)
        if show_steps:
            print("STAGE 1 – LOADED\n", json.dumps(json.loads(loaded), indent=2))
        cleaned = await self.validate(loaded)
        if show_steps:
            print("\nSTAGE 2 – VALIDATED\n", json.dumps(json.loads(cleaned), indent=2))
        analysis = await self.calculate(cleaned, budget)
        if show_steps:
            print("\nSTAGE 3 – CALCULATED\n", json.dumps(json.loads(analysis), indent=2))
        report_text = await self.report(analysis)
        if show_steps:
            print("\nSTAGE 4 – REPORT\n", report_text)
        return {"loaded": json.loads(loaded), "cleaned": json.loads(cleaned),
                "analysis": json.loads(analysis), "report": report_text}

"""Entry point: runs the harness and saves a report."""
import json
from datetime import datetime
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table
from src.harness import run_suite

load_dotenv()
console = Console()

SUITE = "test_suites/customer_support.json"
MODEL = "claude-sonnet-4-5"

def main():
    console.print(f"[bold cyan]Running eval suite:[/] {SUITE}")
    console.print(f"[bold cyan]Model under test:[/] {MODEL}\n")

    results = run_suite(SUITE, MODEL, use_judge=True)
    df = pd.DataFrame(results)

    # Pretty table
    table = Table(title="Eval Results")
    for col in ["id", "category", "composite_score", "judge_score", "latency_sec"]:
        table.add_column(col)
    for _, row in df.iterrows():
        table.add_row(
            row["id"], row["category"],
            f"{row['composite_score']:.2f}",
            f"{row['judge_score']:.2f}" if row["judge_score"] is not None else "—",
            f"{row['latency_sec']}s"
        )
    console.print(table)

    # Summary
    console.print(f"\n[bold green]Overall composite:[/] {df['composite_score'].mean():.3f}")
    console.print(f"[bold green]Avg latency:[/] {df['latency_sec'].mean():.2f}s")

    # Persist
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = Path("results") / f"eval_{ts}.csv"
    df.to_csv(out, index=False, encoding="utf-8-sig")
    console.print(f"\n[dim]Saved: {out}[/]")

if __name__ == "__main__":
    main()
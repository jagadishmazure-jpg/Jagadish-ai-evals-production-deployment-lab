"""Demo: simulated production stream, online vs offline, flywheel."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from ai_evals_production_deployment import flywheel_round, generate_traffic, summarise_stream


def main() -> int:
    stream = generate_traffic(10_000, seed=42)
    summary = summarise_stream(stream)
    print(f"Simulated production day: {summary['total']} interactions (fictional, seeded)")
    for category, count in sorted(summary["by_category"].items()):
        print(f"  {category}: {count}")
    print(f"Incorrect: {summary['incorrect']} ({summary['incorrect_rate']:.1%}; "
          "rate deliberately elevated so patterns are visible - at real volume")
    print("even 1% wrong is thousands of failures a day)")

    dataset: list = []
    for round_no in (1, 2):
        stats = flywheel_round(stream, dataset)
        print(f"\nFlywheel round {round_no}: flagged/blocked={stats['online_flagged_or_blocked']} "
              f"blocked={stats['blocked']} offline_sampled={stats['offline_sampled']}")
        print(f"  reference dataset: +{stats['dataset_added']} new patterns, "
              f"size now {stats['dataset_size']}")
        print(f"  cost {stats['cost_units']} units vs {stats['cost_if_all_offline']} "
              "if every interaction got the deep offline check")
    print("\nLesson: online checks protect the user now; offline checks on a sample")
    print("find the subtle failures and grow the dataset for the next validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

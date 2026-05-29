import argparse
from airbnb_ops.config import PipelineConfig
from airbnb_ops.extract import read_csv_checked
from airbnb_ops.pii import handle_pii
from airbnb_ops.transform import build_neighbourhood_summary
from airbnb_ops.validate import validate_summary

def main():
    parser = argparse.ArgumentParser(
        description="Airbnb Ops Pipeline - HW01-A"
    )
    parser.add_argument(
        "command",
        choices=["run"],
        help="command to run the pipeline"
    )
    args = parser.parse_args()

    if args.command == "run":
        print("Starting Airbnb pipeline...")
        config = PipelineConfig()

        # Extract
        listings = read_csv_checked(config.listings_path)
        segments = read_csv_checked(config.segments_path)

        # PII
        clean = handle_pii(listings)

        # Transform
        summary = build_neighbourhood_summary(clean, segments)

        # Validate
        validate_summary(summary)

        # Save CSV
        config.output_path.parent.mkdir(parents=True, exist_ok=True)
        summary.to_csv(config.output_path, index=False)
        print(f"Summary saved to {config.output_path}")

        # Build report
        report_lines = [
            "# HW01-A Run Report",
            "",
            "Pipeline executed successfully.",
            "",
            f"- Input listings: {len(listings)}",
            f"- Neighbourhoods: {len(summary)}",
            f"- Output rows: {len(summary)}",
            "",
            "## Summary table",
            summary.to_markdown(index=False)
        ]
        config.report_path.parent.mkdir(parents=True, exist_ok=True)
        config.report_path.write_text("\n".join(report_lines))
        print(f"Report saved to {config.report_path}")

if __name__ == "__main__":
    main()
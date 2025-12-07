#!/usr/bin/env python3
"""
Main script to run the complete Shishupal name analysis pipeline
"""
import sys
from pathlib import Path

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).parent))

import download_data
import analyze_shishupal
import visualize_results


def main():
    """Run the complete analysis pipeline"""
    print("=" * 80)
    print("SHISHUPAL NAME ANALYSIS - INDIA")
    print("=" * 80)
    print("\nThis analysis examines the frequency of the name 'Shishupal' across")
    print("Indian states, inspired by a Goan postman whose name was registered")
    print("as 'Shishupal' instead of the intended 'Yashapal'.\n")
    print("=" * 80)

    # Step 1: Download data
    print("\nSTEP 1: Downloading data from Archive.org...")
    print("-" * 80)
    try:
        download_data.main() if hasattr(download_data, 'main') else download_data.download_all_data()
    except Exception as e:
        print(f"Error during download: {e}")
        print("Continuing with existing data if available...")

    # Step 2: Analyze data
    print("\n\nSTEP 2: Analyzing name frequencies...")
    print("-" * 80)
    try:
        analyze_shishupal.main()
    except Exception as e:
        print(f"Error during analysis: {e}")
        return

    # Step 3: Create visualizations
    print("\n\nSTEP 3: Creating visualizations...")
    print("-" * 80)
    try:
        visualize_results.main()
    except Exception as e:
        print(f"Error creating visualizations: {e}")
        print("Analysis results are still available in the data/processed directory")

    print("\n" + "=" * 80)
    print("ANALYSIS PIPELINE COMPLETE!")
    print("=" * 80)
    print("\nResults can be found in:")
    print("  - data/processed/    : Analysis results (JSON and TXT)")
    print("  - visualizations/    : Charts and graphs")
    print("=" * 80)


if __name__ == "__main__":
    main()

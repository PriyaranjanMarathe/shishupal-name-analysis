"""
Analyze the frequency of the name "Shishupal" across Indian states
"""
import pandas as pd
import json
from pathlib import Path
from collections import defaultdict

DATA_DIR = Path(__file__).parent.parent / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Names to search for
TARGET_NAMES = [
    'Shishupal',
    'Shishupala',
    'Shishupaala',
    'Sishupal',
    'Yashapal',  # The intended name
    'Yashpal',
    'Yashopal'
]


def load_csv_file(filepath):
    """Load a CSV file with error handling"""
    try:
        # Try different encodings
        for encoding in ['utf-8', 'latin-1', 'iso-8859-1']:
            try:
                df = pd.read_csv(filepath, encoding=encoding)
                print(f"Loaded {filepath.name} with {encoding} encoding: {len(df)} rows")
                return df
            except UnicodeDecodeError:
                continue

        print(f"Could not decode {filepath.name} with any encoding")
        return None
    except Exception as e:
        print(f"Error loading {filepath.name}: {e}")
        return None


def analyze_name_frequency(df, state_name):
    """Analyze frequency of target names in a dataframe"""
    results = {}

    # Normalize column names (case-insensitive)
    df.columns = df.columns.str.lower().str.strip()

    # Find the name column
    name_col = None
    for col in df.columns:
        if 'name' in col:
            name_col = col
            break

    if name_col is None:
        print(f"Warning: Could not find name column in {state_name}")
        print(f"Available columns: {df.columns.tolist()}")
        return results

    # Search for each target name (case-insensitive)
    for target_name in TARGET_NAMES:
        matches = df[df[name_col].str.lower().str.strip() == target_name.lower()]

        if len(matches) > 0:
            # Calculate total occurrences
            total = 0

            # Try to find count columns
            for col in ['total', 'count', 'frequency', 'male', 'female']:
                if col in df.columns:
                    if col == 'total':
                        total = matches[col].sum()
                        break
                    elif col == 'male' or col == 'female':
                        # If we have male/female columns but no total
                        male_col = 'male' if 'male' in df.columns else None
                        female_col = 'female' if 'female' in df.columns else None
                        if male_col and female_col:
                            total = matches[male_col].sum() + matches[female_col].sum()
                            break

            # If still no total, just count rows
            if total == 0:
                total = len(matches)

            results[target_name] = {
                'count': int(total),
                'records': len(matches),
                'data': matches.to_dict('records')
            }

    return results


def analyze_all_states():
    """Analyze all available state data files"""
    all_results = {}
    summary = defaultdict(lambda: defaultdict(int))

    # Find all CSV files in raw data directory
    csv_files = list(RAW_DATA_DIR.glob('*.csv'))

    if not csv_files:
        print(f"No CSV files found in {RAW_DATA_DIR}")
        return all_results, summary

    print(f"Found {len(csv_files)} CSV files to analyze\n")

    for csv_file in csv_files:
        state_name = csv_file.stem.replace('-', ' ').title()
        print(f"\nAnalyzing {state_name}...")

        df = load_csv_file(csv_file)
        if df is None:
            continue

        results = analyze_name_frequency(df, state_name)

        if results:
            all_results[state_name] = results
            print(f"Found matches in {state_name}:")
            for name, data in results.items():
                print(f"  - {name}: {data['count']} occurrences")
                summary[name]['total'] += data['count']
                summary[name]['states'] += 1
        else:
            print(f"No matches found in {state_name}")

    return all_results, summary


def save_results(all_results, summary):
    """Save analysis results to JSON files"""
    # Save detailed results
    detailed_file = PROCESSED_DATA_DIR / 'shishupal_detailed_results.json'
    with open(detailed_file, 'w', encoding='utf-8') as f:
        json.dump(all_results, f, indent=2, ensure_ascii=False)
    print(f"\nDetailed results saved to {detailed_file}")

    # Save summary
    summary_file = PROCESSED_DATA_DIR / 'shishupal_summary.json'
    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(dict(summary), f, indent=2, ensure_ascii=False)
    print(f"Summary saved to {summary_file}")

    # Create a readable summary report
    report_file = PROCESSED_DATA_DIR / 'shishupal_report.txt'
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("SHISHUPAL NAME FREQUENCY ANALYSIS - INDIA\n")
        f.write("=" * 80 + "\n\n")

        f.write("SUMMARY:\n")
        f.write("-" * 80 + "\n")
        for name, data in summary.items():
            f.write(f"\n{name}:\n")
            f.write(f"  Total occurrences: {data['total']}\n")
            f.write(f"  Found in {data['states']} state(s)\n")

        f.write("\n\nDETAILED RESULTS BY STATE:\n")
        f.write("-" * 80 + "\n")
        for state, results in all_results.items():
            f.write(f"\n{state}:\n")
            for name, data in results.items():
                f.write(f"  {name}: {data['count']} occurrences\n")

    print(f"Report saved to {report_file}\n")


def main():
    """Main analysis function"""
    print("Starting Shishupal name analysis...\n")

    all_results, summary = analyze_all_states()

    if all_results:
        save_results(all_results, summary)

        print("\n" + "=" * 80)
        print("ANALYSIS COMPLETE")
        print("=" * 80)
        print("\nKey Findings:")
        for name, data in summary.items():
            print(f"  {name}: {data['total']} total occurrences across {data['states']} state(s)")
    else:
        print("\nNo data found. Please run download_data.py first to fetch the dataset.")


if __name__ == "__main__":
    main()

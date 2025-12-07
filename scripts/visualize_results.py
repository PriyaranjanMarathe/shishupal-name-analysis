"""
Create visualizations for Shishupal name analysis
"""
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
VIZ_DIR = Path(__file__).parent.parent / "visualizations"

# Create visualizations directory
VIZ_DIR.mkdir(parents=True, exist_ok=True)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)


def load_results():
    """Load analysis results"""
    summary_file = PROCESSED_DATA_DIR / 'shishupal_summary.json'
    detailed_file = PROCESSED_DATA_DIR / 'shishupal_detailed_results.json'

    if not summary_file.exists():
        print(f"Results file not found: {summary_file}")
        return None, None

    with open(summary_file, 'r') as f:
        summary = json.load(f)

    with open(detailed_file, 'r') as f:
        detailed = json.load(f)

    return summary, detailed


def plot_name_comparison(summary):
    """Create bar chart comparing different name variations"""
    names = list(summary.keys())
    totals = [summary[name]['total'] for name in names]

    plt.figure(figsize=(14, 8))
    bars = plt.bar(names, totals, color='steelblue', alpha=0.8, edgecolor='black')

    # Highlight Shishupal variations in red
    for i, name in enumerate(names):
        if 'shishu' in name.lower():
            bars[i].set_color('crimson')
            bars[i].set_alpha(0.9)

    plt.xlabel('Name', fontsize=14, fontweight='bold')
    plt.ylabel('Total Occurrences', fontsize=14, fontweight='bold')
    plt.title('Name Frequency Comparison Across Indian States', fontsize=16, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

    # Add value labels on bars
    for i, (name, total) in enumerate(zip(names, totals)):
        plt.text(i, total, str(total), ha='center', va='bottom', fontweight='bold')

    output_file = VIZ_DIR / 'name_comparison.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Saved: {output_file}")
    plt.close()


def plot_state_distribution(detailed):
    """Create visualization of state-wise distribution"""
    # Prepare data
    state_data = []
    for state, names in detailed.items():
        for name, data in names.items():
            state_data.append({
                'State': state,
                'Name': name,
                'Count': data['count']
            })

    if not state_data:
        print("No state data to visualize")
        return

    df = pd.DataFrame(state_data)

    # Create grouped bar chart
    plt.figure(figsize=(16, 10))

    # Filter for Shishupal variations
    shishupal_df = df[df['Name'].str.lower().str.contains('shishu')]

    if len(shishupal_df) > 0:
        pivot_df = shishupal_df.pivot(index='State', columns='Name', values='Count')
        pivot_df.plot(kind='bar', ax=plt.gca(), color=['crimson', 'darkred', 'indianred', 'lightcoral'])

        plt.xlabel('State', fontsize=14, fontweight='bold')
        plt.ylabel('Number of Occurrences', fontsize=14, fontweight='bold')
        plt.title('Shishupal Name Variations by State', fontsize=16, fontweight='bold')
        plt.xticks(rotation=45, ha='right')
        plt.legend(title='Name Variation', bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()

        output_file = VIZ_DIR / 'shishupal_by_state.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"Saved: {output_file}")
        plt.close()


def plot_yashapal_comparison(detailed):
    """Compare Shishupal vs Yashapal (the intended name)"""
    shishupal_total = 0
    yashapal_total = 0

    for state, names in detailed.items():
        for name, data in names.items():
            if 'shishu' in name.lower():
                shishupal_total += data['count']
            elif 'yash' in name.lower():
                yashapal_total += data['count']

    # Create pie chart
    if shishupal_total > 0 or yashapal_total > 0:
        plt.figure(figsize=(10, 8))

        sizes = [shishupal_total, yashapal_total]
        labels = [f'Shishupal\n({shishupal_total})', f'Yashapal/Yashpal\n({yashapal_total})']
        colors = ['crimson', 'steelblue']
        explode = (0.1, 0)

        plt.pie(sizes, explode=explode, labels=labels, colors=colors,
                autopct='%1.1f%%', shadow=True, startangle=90,
                textprops={'fontsize': 14, 'fontweight': 'bold'})

        plt.title('Shishupal vs Yashapal (Intended Name) - Total Comparison',
                  fontsize=16, fontweight='bold', pad=20)

        output_file = VIZ_DIR / 'shishupal_vs_yashapal.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"Saved: {output_file}")
        plt.close()


def create_summary_table(summary, detailed):
    """Create a summary table image"""
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.axis('tight')
    ax.axis('off')

    # Prepare table data
    table_data = []
    table_data.append(['Name', 'Total Occurrences', 'States Found'])

    for name, data in summary.items():
        table_data.append([name, data['total'], data['states']])

    # Create table
    table = ax.table(cellText=table_data, cellLoc='left', loc='center',
                     colWidths=[0.4, 0.3, 0.3])

    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1, 2)

    # Style header row
    for i in range(3):
        table[(0, i)].set_facecolor('#4472C4')
        table[(0, i)].set_text_props(weight='bold', color='white')

    # Highlight Shishupal rows
    for i, (name, _) in enumerate(summary.items(), start=1):
        if 'shishu' in name.lower():
            for j in range(3):
                table[(i, j)].set_facecolor('#FFE6E6')

    plt.title('Name Frequency Summary', fontsize=16, fontweight='bold', pad=20)

    output_file = VIZ_DIR / 'summary_table.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Saved: {output_file}")
    plt.close()


def main():
    """Generate all visualizations"""
    print("Loading results...")
    summary, detailed = load_results()

    if summary is None:
        print("\nNo results found. Please run analyze_shishupal.py first.")
        return

    print("\nGenerating visualizations...\n")

    plot_name_comparison(summary)
    plot_state_distribution(detailed)
    plot_yashapal_comparison(detailed)
    create_summary_table(summary, detailed)

    print(f"\nAll visualizations saved to {VIZ_DIR}")


if __name__ == "__main__":
    main()

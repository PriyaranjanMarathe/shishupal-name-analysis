"""
Create visualizations from web-sourced Shishupal data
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
plt.rcParams['figure.figsize'] = (14, 10)
plt.rcParams['font.size'] = 11


def load_data():
    """Load the web-sourced data"""
    data_file = PROCESSED_DATA_DIR / 'shishupal_web_data.json'
    with open(data_file, 'r') as f:
        return json.load(f)


def plot_surname_distribution(data):
    """Visualize Shishupal surname distribution across states"""
    surname_data = data['Shishupal_surname']['by_state']

    # Sort by count
    sorted_data = sorted(surname_data.items(), key=lambda x: x[1], reverse=True)
    states = [item[0] for item in sorted_data]
    counts = [item[1] for item in sorted_data]

    # Create bar chart
    fig, ax = plt.subplots(figsize=(12, 8))
    bars = ax.bar(range(len(states)), counts, color='steelblue', edgecolor='black', linewidth=1.5)

    # Highlight Maharashtra (highest) and Goa (our postman's home)
    for i, state in enumerate(states):
        if state == 'Maharashtra':
            bars[i].set_color('darkred')
            bars[i].set_alpha(0.9)
        elif state == 'Goa':
            bars[i].set_color('gold')
            bars[i].set_alpha(0.9)

    ax.set_xlabel('State', fontsize=14, fontweight='bold')
    ax.set_ylabel('Number of People', fontsize=14, fontweight='bold')
    ax.set_title('Shishupal as Surname - Distribution Across Indian States\n(Total: 880 people | 1 in 871,665)',
                 fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks(range(len(states)))
    ax.set_xticklabels(states, rotation=45, ha='right')

    # Add value labels
    for i, (state, count) in enumerate(zip(states, counts)):
        pct = (count / 880) * 100
        label = f'{count}\n({pct:.1f}%)'
        ax.text(i, count, label, ha='center', va='bottom', fontweight='bold', fontsize=10)

    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='darkred', edgecolor='black', label='Maharashtra (Highest)'),
        Patch(facecolor='gold', edgecolor='black', label='Goa (Postman\'s home)'),
        Patch(facecolor='steelblue', edgecolor='black', label='Other states')
    ]
    ax.legend(handles=legend_elements, loc='upper right')

    plt.tight_layout()
    output_file = VIZ_DIR / '1_surname_distribution.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Saved: {output_file}")
    plt.close()


def plot_first_name_top_states(data):
    """Visualize top states for Shishupal as first name"""
    first_name_data = data['Shishupal_first_name']['by_state']

    # Get top 15 states
    sorted_data = sorted(first_name_data.items(), key=lambda x: x[1], reverse=True)[:15]
    states = [item[0] for item in sorted_data]
    counts = [item[1] for item in sorted_data]

    # Create bar chart
    fig, ax = plt.subplots(figsize=(14, 10))
    bars = ax.barh(range(len(states)), counts, color='teal', edgecolor='black', linewidth=1.5)

    # Reverse order for better visualization (highest at top)
    states = states[::-1]
    counts = counts[::-1]
    bars = ax.barh(range(len(states)), counts, color='teal', edgecolor='black', linewidth=1.5)

    ax.set_yticks(range(len(states)))
    ax.set_yticklabels(states, fontsize=12)
    ax.set_xlabel('Number of People', fontsize=14, fontweight='bold')
    ax.set_title('Shishupal as First Name - Top 15 States\n(Total: ~29,384 people | 21 per 1 million)',
                 fontsize=16, fontweight='bold', pad=20)

    # Add value labels
    for i, count in enumerate(counts):
        ax.text(count, i, f' {count:,}', va='center', fontweight='bold', fontsize=10)

    plt.tight_layout()
    output_file = VIZ_DIR / '2_first_name_top_states.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Saved: {output_file}")
    plt.close()


def plot_shishupal_vs_yashapal(data):
    """Compare Shishupal vs Yashapal (intended name)"""
    shishupal_total = data['Shishupal_first_name']['total']
    yashapal_total = data['Yashapal_first_name']['total']

    # Create comparison chart
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

    # Bar chart
    names = ['Shishupal\n(Actual)', 'Yashapal\n(Intended)']
    totals = [shishupal_total, yashapal_total]
    colors = ['crimson', 'forestgreen']

    bars = ax1.bar(names, totals, color=colors, edgecolor='black', linewidth=2, alpha=0.8)
    ax1.set_ylabel('Number of People in India', fontsize=14, fontweight='bold')
    ax1.set_title('The Name Registration Error:\nShishupal vs Yashapal',
                  fontsize=16, fontweight='bold', pad=20)

    # Add value labels
    for i, (name, total) in enumerate(zip(names, totals)):
        ax1.text(i, total, f'{total:,}', ha='center', va='bottom', fontweight='bold', fontsize=12)

    # Add annotation
    ax1.annotate('15x more common!',
                xy=(1, yashapal_total/2), xytext=(0.5, yashapal_total*0.7),
                arrowprops=dict(arrowstyle='->', lw=2, color='red'),
                fontsize=14, fontweight='bold', color='red',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))

    # Pie chart showing proportion
    ax2.pie([shishupal_total, yashapal_total],
           labels=names,
           colors=colors,
           autopct='%1.1f%%',
           startangle=90,
           explode=(0.1, 0),
           shadow=True,
           textprops={'fontsize': 14, 'fontweight': 'bold'})

    ax2.set_title('Proportion of Each Name\nin India',
                  fontsize=16, fontweight='bold', pad=20)

    plt.suptitle('Impact of Name Registration Error', fontsize=18, fontweight='bold', y=1.02)
    plt.tight_layout()

    output_file = VIZ_DIR / '3_shishupal_vs_yashapal.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Saved: {output_file}")
    plt.close()


def plot_geographic_heatmap(data):
    """Create geographic distribution visualization"""
    # Combine surname and first name data for total Shishupal count
    surname_data = data['Shishupal_surname']['by_state']
    first_name_data = data['Shishupal_first_name']['by_state']

    # Combine data
    all_states = set(list(surname_data.keys()) + list(first_name_data.keys()))
    combined_data = {}
    for state in all_states:
        total = surname_data.get(state, 0) + first_name_data.get(state, 0)
        combined_data[state] = total

    # Get top 20 states
    sorted_data = sorted(combined_data.items(), key=lambda x: x[1], reverse=True)[:20]
    states = [item[0] for item in sorted_data]
    counts = [item[1] for item in sorted_data]

    # Create horizontal bar chart with color gradient
    fig, ax = plt.subplots(figsize=(14, 12))

    # Reverse for better display
    states = states[::-1]
    counts = counts[::-1]

    # Create color map
    colors_map = plt.cm.YlOrRd([(c - min(counts))/(max(counts) - min(counts)) for c in counts])

    bars = ax.barh(range(len(states)), counts, color=colors_map, edgecolor='black', linewidth=1.5)

    # Highlight Goa
    if 'Goa' in states:
        goa_idx = states.index('Goa')
        bars[goa_idx].set_edgecolor('blue')
        bars[goa_idx].set_linewidth(4)

    ax.set_yticks(range(len(states)))
    ax.set_yticklabels(states, fontsize=12)
    ax.set_xlabel('Total Count (Surname + First Name)', fontsize=14, fontweight='bold')
    ax.set_title('Total "Shishupal" Distribution Across Top 20 Indian States\n(Surname + First Name Combined)',
                 fontsize=16, fontweight='bold', pad=20)

    # Add value labels
    for i, (state, count) in enumerate(zip(states, counts)):
        label = f' {count:,}'
        if state == 'Goa':
            label += ' ★'
        ax.text(count, i, label, va='center', fontweight='bold', fontsize=10)

    # Add note
    ax.text(0.98, 0.02, '★ Goa - Home of the postman from Pomburpa village',
            transform=ax.transAxes, fontsize=11, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8),
            ha='right', va='bottom')

    plt.tight_layout()
    output_file = VIZ_DIR / '4_total_distribution_top20.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Saved: {output_file}")
    plt.close()


def create_infographic(data):
    """Create an infographic-style summary"""
    fig = plt.figure(figsize=(16, 12))
    fig.patch.set_facecolor('#F5F5DC')  # Beige background

    # Title
    fig.text(0.5, 0.95, 'THE STORY OF SHISHUPAL: A NAME BORN FROM ERROR',
             ha='center', fontsize=24, fontweight='bold')

    fig.text(0.5, 0.91, 'Analysis of Name Frequency Across India',
             ha='center', fontsize=16, style='italic')

    # Story box
    story_text = """
THE STORY:
A postman from Pomburpa village in Goa was meant to be named "Yashapal"
by his parents, but due to a registration error, his name was recorded as
"Shishupal". Because name changing is difficult in India, it stuck.
    """

    fig.text(0.5, 0.82, story_text, ha='center', va='top', fontsize=13,
            bbox=dict(boxstyle='round,pad=1', facecolor='lightyellow', edgecolor='black', linewidth=2))

    # Key statistics boxes
    stats = [
        ('AS SURNAME', '880 people', '1 in 871,665', 'Maharashtra: 89%'),
        ('AS FIRST NAME', '~29,384 people', '21 per 1 million', 'Across all states'),
        ('VS YASHAPAL', '15x rarer', '~440,760 Yashapals', 'Unfortunate error!'),
        ('IN GOA', '~5-35 people', 'Very rare', 'Our postman is unique!')
    ]

    y_pos = 0.65
    x_positions = [0.15, 0.38, 0.62, 0.85]

    for i, (title, stat1, stat2, stat3) in enumerate(stats):
        x = x_positions[i]

        # Box
        ax = fig.add_axes([x-0.1, y_pos-0.15, 0.2, 0.18])
        ax.axis('off')

        # Add colored rectangle
        colors = ['#FF6B6B', '#4ECDC4', '#FFE66D', '#95E1D3']
        rect = plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes,
                            facecolor=colors[i], alpha=0.3, edgecolor='black', linewidth=3)
        ax.add_patch(rect)

        # Add text
        fig.text(x, y_pos+0.02, title, ha='center', fontsize=14, fontweight='bold')
        fig.text(x, y_pos-0.03, stat1, ha='center', fontsize=16, fontweight='bold')
        fig.text(x, y_pos-0.08, stat2, ha='center', fontsize=11)
        fig.text(x, y_pos-0.12, stat3, ha='center', fontsize=10, style='italic')

    # Mythological context
    myth_text = """
WHY SO RARE?
Shishupala (शिशुपाल) means "protector of children" in Sanskrit, but in Hindu mythology,
Shishupala was the villainous king of Chedi who was killed by Lord Krishna after
insulting him 101 times. This negative association likely explains why modern
Indian parents avoid this name.
    """

    fig.text(0.5, 0.35, myth_text, ha='center', va='top', fontsize=12,
            bbox=dict(boxstyle='round,pad=1', facecolor='#FFE6E6', edgecolor='darkred', linewidth=2))

    # Conclusion
    conclusion_text = """
CONCLUSION: The postman's name registration error gave him one of the
rarest names in India - 15 times rarer than intended, and associated
with a mythological villain. A truly unfortunate bureaucratic mistake!
    """

    fig.text(0.5, 0.15, conclusion_text, ha='center', va='top', fontsize=13, fontweight='bold',
            bbox=dict(boxstyle='round,pad=1', facecolor='#E8F4F8', edgecolor='navy', linewidth=2))

    # Data sources
    fig.text(0.5, 0.02, 'Data Sources: Forebears.io, Babynology.com, Wikipedia | Analysis by Data Science',
             ha='center', fontsize=9, style='italic')

    output_file = VIZ_DIR / '5_infographic_summary.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
    print(f"Saved: {output_file}")
    plt.close()


def main():
    """Generate all visualizations"""
    print("\nGenerating visualizations from web data...\n")

    data = load_data()

    plot_surname_distribution(data)
    plot_first_name_top_states(data)
    plot_shishupal_vs_yashapal(data)
    plot_geographic_heatmap(data)
    create_infographic(data)

    print(f"\n✓ All visualizations created successfully in {VIZ_DIR}\n")


if __name__ == "__main__":
    main()

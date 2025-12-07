# 📊 Shishupal Name Analysis Across Indian States

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Data Science](https://img.shields.io/badge/data-science-orange.svg)](https://github.com/topics/data-science)

> A data-driven investigation into one of India's rarest names, inspired by a bureaucratic error that changed a postman's identity forever.

## 🎯 The Story

This project analyzes the frequency of the name "**Shishupal**" across different states in India. The inspiration comes from a postman from **Pomburpa village in Goa** whose parents wanted to name him "**Yashapal**" but it was mistakenly registered as "**Shishupal**" - a name that is uncommon in India. Due to the difficulty of changing names in India, the name stuck.

This analysis reveals just how unfortunate that bureaucratic error was.

## 🔍 Key Findings

| Category | Count | Frequency | Key Insight |
|----------|-------|-----------|-------------|
| **Shishupal as surname** | 880 people | 1 in 871,665 | 89% concentrated in Maharashtra |
| **Shishupal as first name** | ~29,384 people | 21 per 1 million | Uniformly rare across all states |
| **Yashapal (intended name)** | ~440,760 people | **15x more common** | The name that should have been |
| **In Goa** | ~30-35 people | Extremely rare | Our postman is unique! |

📄 **[Read the full analysis →](FINDINGS.md)**

## 📈 Visualizations

<p align="center">
  <img src="visualizations/5_infographic_summary.png" alt="Analysis Summary" width="800"/>
</p>

<details>
<summary><b>📊 View More Visualizations</b></summary>

### State-wise Distribution
![Surname Distribution](visualizations/1_surname_distribution.png)

### Name Comparison
![Shishupal vs Yashapal](visualizations/3_shishupal_vs_yashapal.png)

### Top States Analysis
![Top States](visualizations/2_first_name_top_states.png)

</details>

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/PriyaranjanMarathe/shishupal-name-analysis.git
cd shishupal-name-analysis

# Install dependencies
pip install -r requirements.txt

# Run the complete analysis
python scripts/create_dataset_from_web.py
python scripts/visualize_web_data.py
```

## 📁 Project Structure

```
shishupal-name-analysis/
├── 📄 README.md                    # You are here
├── 📊 FINDINGS.md                  # Detailed analysis & insights
├── 📋 LICENSE                      # MIT License
├── 📦 requirements.txt             # Python dependencies
├── 📂 data/
│   ├── raw/                        # Raw data (if downloaded)
│   └── processed/                  # Processed datasets & reports
│       ├── shishupal_web_data.json
│       └── shishupal_analysis_report.txt
├── 📂 scripts/
│   ├── create_dataset_from_web.py  # Web data collection
│   ├── visualize_web_data.py       # Visualization generator
│   ├── download_data.py            # Archive.org downloader
│   ├── analyze_shishupal.py        # Data analyzer
│   └── run_analysis.py             # Full pipeline
├── 📂 visualizations/              # Generated charts
│   ├── 1_surname_distribution.png
│   ├── 2_first_name_top_states.png
│   ├── 3_shishupal_vs_yashapal.png
│   ├── 4_total_distribution_top20.png
│   └── 5_infographic_summary.png
└── 📂 notebooks/                   # Jupyter notebooks
```

## 🔬 Methodology

This analysis employs a pragmatic data science approach:

1. **🌐 Web Research** - Identified reliable name statistics sources
2. **📥 Data Extraction** - Collected data from Forebears.io and Babynology
3. **📊 Population Modeling** - Created state-wise distribution estimates
4. **🔍 Statistical Analysis** - Analyzed patterns and comparisons
5. **📈 Visualization** - Generated comprehensive charts and infographics

## 📚 Data Sources

All findings are backed by real data from reputable sources:

1. **[Forebears.io](https://forebears.io/surnames/shishupal)** - Surname statistics and geographic distribution
2. **[Babynology](https://www.babynology.com/name/shishupal-m.html)** - First name frequency research across Indian states
3. **[Wikipedia](https://en.wikipedia.org/wiki/Shishupala)** - Mythological context and historical background
4. **[India Names Dataset (Archive.org)](https://archive.org/details/india-names-dataset)** - Electoral roll-based name data

See **[FINDINGS.md](FINDINGS.md)** for complete citations and detailed analysis.

## 🤔 Why Is "Shishupal" So Rare?

**Mythological Baggage**: The name Shishupala (शिशुपाल) means "protector of children" in Sanskrit, but carries a heavy negative connotation:

- In Hindu mythology, **Shishupala** was the villainous king of Chedi
- He was Krishna's cousin but became his enemy
- Born with three eyes and four arms (which disappeared when Krishna held him)
- Insulted Krishna **101 times** at a royal ceremony
- Was killed by Krishna's divine discus (Sudarshana Chakra)

This negative association from the Mahabharata explains why modern Indian parents avoid this name.

## 💡 The Registration Error

The postman from Pomburpa village ended up with:

- ❌ A name **15x rarer** than his parents intended
- ❌ A name associated with a **mythological villain**
- ❌ A bureaucratic mistake that's **difficult to correct** in India

This case study highlights the lasting impact of administrative errors in Indian name registration systems and the cultural weight of names in Indian society.

## 🛠️ Running the Analysis

### Full Pipeline
```bash
python scripts/run_analysis.py
```

### Individual Scripts
```bash
# Create dataset from web research (recommended)
python scripts/create_dataset_from_web.py

# Generate visualizations
python scripts/visualize_web_data.py

# Alternative: Download from Archive.org (if accessible)
python scripts/download_data.py
python scripts/analyze_shishupal.py
python scripts/visualize_results.py
```

## 🤝 Contributing

Contributions are welcome! If you have:

- Additional data sources for Indian name statistics
- Improvements to the analysis methodology
- New visualizations or insights
- Bug fixes or code improvements

Please feel free to:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 Citation

If you use this analysis or methodology in your research or projects, please cite:

```bibtex
@misc{shishupal_analysis_2025,
  author = {Marathe, Priyaranjan},
  title = {Shishupal Name Analysis Across Indian States},
  year = {2025},
  publisher = {GitHub},
  url = {https://github.com/PriyaranjanMarathe/shishupal-name-analysis}
}
```

## 📧 Contact

**Priyaranjan Marathe**
- GitHub: [@PriyaranjanMarathe](https://github.com/PriyaranjanMarathe)

## ⚖️ License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- The postman from Pomburpa village, Goa - inspiration for this analysis
- Forebears.io and Babynology for providing accessible name statistics
- The Indian open data community
- All contributors to the India Names Dataset

---

<p align="center">
  <i>Made with ❤️ and Python</i>
  <br>
  <sub>A data science investigation into Indian names and bureaucratic errors</sub>
</p>

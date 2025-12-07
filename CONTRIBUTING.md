# Contributing to Shishupal Name Analysis

First off, thank you for considering contributing to this project! 🙏

## How Can I Contribute?

### 🐛 Reporting Bugs

If you find a bug, please create an issue with:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected vs actual behavior
- Your environment (OS, Python version)
- Screenshots if applicable

### 💡 Suggesting Enhancements

We welcome ideas for:
- Additional data sources for Indian name statistics
- New visualization types
- Analysis methodology improvements
- Code optimizations
- Documentation improvements

### 🔍 Adding Data Sources

If you know of additional reliable sources for Indian name frequency data:
1. Verify the source is reputable and publicly accessible
2. Document the data format and access method
3. Create a script to fetch/process the data
4. Update the README and FINDINGS.md with source attribution

### 📊 Adding Visualizations

New visualization ideas are welcome! Please ensure:
- Visualizations are clear and informative
- Code follows the existing style
- Output files use descriptive names
- Visualizations are saved to the `visualizations/` directory

### 🧹 Code Quality

Please ensure your contributions:
- Follow PEP 8 style guidelines
- Include docstrings for functions
- Add comments for complex logic
- Don't break existing functionality

### 📝 Documentation

Help improve documentation by:
- Fixing typos or unclear explanations
- Adding examples
- Improving code comments
- Translating documentation

## Development Process

1. **Fork the repository**
   ```bash
   # Click "Fork" on GitHub, then clone your fork
   git clone https://github.com/YOUR_USERNAME/shishupal-name-analysis.git
   cd shishupal-name-analysis
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clear, concise code
   - Add tests if applicable
   - Update documentation

4. **Test your changes**
   ```bash
   # Run the analysis to ensure nothing breaks
   python scripts/create_dataset_from_web.py
   python scripts/visualize_web_data.py
   ```

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: clear description of your changes"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Go to the original repository on GitHub
   - Click "New Pull Request"
   - Select your fork and branch
   - Provide a clear description of your changes

## Commit Message Guidelines

Use clear, descriptive commit messages:

- `Add: new feature or file`
- `Fix: bug fix`
- `Update: changes to existing functionality`
- `Refactor: code restructuring`
- `Docs: documentation changes`
- `Style: formatting, no code change`

Examples:
```
Add: Tamil Nadu regional name analysis
Fix: incorrect population calculation for Bihar
Update: visualization colors for better accessibility
Docs: add installation troubleshooting section
```

## Code Style

- Use 4 spaces for indentation
- Maximum line length: 100 characters
- Use meaningful variable names
- Add docstrings to functions:
  ```python
  def analyze_name_frequency(df, state_name):
      """
      Analyze frequency of target names in a dataframe

      Args:
          df (pd.DataFrame): Input dataframe with name data
          state_name (str): Name of the state

      Returns:
          dict: Dictionary with name frequency results
      """
  ```

## Questions?

Feel free to:
- Open an issue for questions
- Reach out via GitHub discussions
- Contact the maintainer

Thank you for contributing! 🎉

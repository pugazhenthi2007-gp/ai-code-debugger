# AI Code Debugger + Explainer for Engineering Students

A comprehensive AI-powered tool designed specifically for engineering students in India to debug, understand, and improve their programming skills.

## 🎯 Target Audience

- **Engineering Students** across all branches (CSE, IT, ECE, EEE, Mechanical, Civil, etc.)
- **University Students** from Anna University, VTU, JNTU, Mumbai University, and other major Indian universities
- **Programming Beginners** who want to understand code concepts deeply
- **Exam Preparation** for practical and theory exams

## ✨ Features

### 🔍 Code Analysis
- **Syntax Checking**: Real-time syntax error detection
- **Pattern Analysis**: Identifies common coding mistakes and bad practices
- **Quality Scoring**: Provides a quality score (0-100) for your code
- **Multi-language Support**: Python, C++, Java, JavaScript, and C

### 📚 Code Explanation
- **Line-by-line Explanation**: Understand what each line of code does
- **Concept Identification**: Identifies programming concepts used in your code
- **Best Practices**: Suggests improvements based on industry standards
- **Learning Resources**: Provides curated learning materials

### 🎓 Educational Features
- **Indian Context**: Tailored for Indian engineering curriculum
- **University-specific Resources**: Links to NPTEL, university-specific materials
- **Exam Preparation Tips**: Special focus on practical exams and viva questions
- **Career Guidance**: Resources for placements and skill development

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- Windows/Linux/macOS

### Installation

1. **Clone or Download** the project:
```bash
git clone https://github.com/your-repo/ai-code-debugger.git
cd ai-code-debugger
```

2. **Install Dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the Application**:
```bash
python main.py
```

### First Time Setup
The application will automatically create a `config.json` file with default settings on first run.

## 📖 How to Use

### 1. Input Your Code
- **Type directly** in the code editor
- **Open a file** using File → Open (Ctrl+O)
- **Select the programming language** from the dropdown

### 2. Analyze Your Code
- Click **"Analyze Code"** button or press **F5**
- Wait for the analysis to complete
- Review results in different tabs

### 3. Review Results
- **Debug Analysis**: Find errors, warnings, and issues
- **Code Explanation**: Understand what your code does
- **Improvement Suggestions**: Learn best practices
- **Learning Resources**: Get relevant study materials

## 🏗️ Project Structure

```
ai_code_debugger/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── config.json            # Configuration file (auto-generated)
├── README.md              # This file
├── src/                   # Source code
│   ├── core/              # Core functionality
│   │   ├── code_analyzer.py      # Code analysis engine
│   │   ├── explanation_engine.py # Code explanation engine
│   │   └── __init__.py
│   ├── gui/               # User interface
│   │   ├── main_window.py         # Main GUI window
│   │   └── __init__.py
│   └── utils/             # Utilities
│       ├── config.py              # Configuration manager
│       └── __init__.py
├── data/                  # Data files
│   ├── templates/         # Code templates
│   └── examples/          # Example programs
├── tests/                 # Test files
└── docs/                  # Documentation
```

## 🎨 Features in Detail

### Code Analysis Features
- **Syntax Validation**: Checks for syntax errors in real-time
- **Pattern Matching**: Identifies common anti-patterns and bad practices
- **Complexity Analysis**: Calculates cyclomatic complexity
- **Metrics Calculation**: Lines of code, functions, classes, etc.
- **Security Checks**: Identifies potential security vulnerabilities

### Explanation Features
- **Concept Mapping**: Maps code to programming concepts
- **Educational Explanations**: Student-friendly explanations
- **Example Code**: Provides better alternatives
- **Related Topics**: Suggests related learning topics

### Learning Resources
- **NPTEL Links**: Curated NPTEL course links
- **YouTube Channels**: Indian educator channels
- **Practice Platforms**: CodeChef, HackerRank, LeetCode
- **University Materials**: Specific to Indian universities

## 🎯 Use Cases

### For Students
- **Lab Programs**: Debug and understand lab assignments
- **Exam Preparation**: Prepare for practical exams
- **Concept Learning**: Understand programming concepts deeply
- **Skill Development**: Improve coding skills

### For Teachers
- **Teaching Aid**: Use as a teaching tool
- **Assignment Evaluation**: Quick code review
- **Concept Demonstration**: Show code concepts visually

### For Self-Learners
- **Practice**: Debug and improve your code
- **Learning**: Understand new concepts
- **Career Prep**: Prepare for technical interviews

## 🔧 Customization

### Configuration
Edit `config.json` to customize:
- UI themes and fonts
- Analysis settings
- Language preferences
- Feature toggles

### Adding New Languages
1. Update `config.json` with new language
2. Add patterns in `code_analyzer.py`
3. Add resources in `explanation_engine.py`

## 🐛 Troubleshooting

### Common Issues

**Q: Application doesn't start**
A: Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

**Q: Code analysis is slow**
A: Check file size limit in config (default: 1MB)

**Q: GUI looks distorted**
A: Reset UI settings by deleting `config.json`

**Q: Language not supported**
A: Currently supports Python, C++, Java, JavaScript, and C

### Getting Help
- Check the [Issues](https://github.com/your-repo/ai-code-debugger/issues) page
- Email: support@example.com
- Join our [Discord Community](https://discord.gg/your-server)

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### How to Contribute
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **NPTEL** for providing quality educational content
- **GeeksforGeeks** for programming tutorials
- **Indian Engineering Community** for feedback and suggestions
- **Open Source Contributors** who made this project possible

## 📞 Contact

- **Email**: support@example.com
- **Website**: https://your-website.com
- **GitHub**: https://github.com/your-repo/ai-code-debugger

## 🗺️ Roadmap

### Version 1.1 (Planned)
- [ ] More programming languages (Rust, Go, Kotlin)
- [ ] Integration with online compilers
- [ ] Code execution and testing
- [ ] Dark theme support

### Version 1.2 (Planned)
- [ ] AI-powered code generation suggestions
- [ ] Integration with IDEs (VS Code plugin)
- [ ] Mobile app version
- [ ] Collaborative features

### Version 2.0 (Future)
- [ ] Machine learning-based analysis
- [ ] Personalized learning paths
- [ ] Integration with learning management systems
- [ ] Advanced debugging features

---

**Made with ❤️ for Indian Engineering Students**

If you find this tool helpful, please give us a ⭐ on GitHub!

---

*Last Updated: February 2026*

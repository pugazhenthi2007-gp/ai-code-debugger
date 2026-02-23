"""
Code Analysis Module for AI Code Debugger + Explainer
Handles syntax checking, error detection, and code quality analysis
"""

import re
import ast
import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass

@dataclass
class CodeIssue:
    """Represents a code issue (error, warning, or suggestion)"""
    line: int
    column: int
    severity: str  # 'error', 'warning', 'info'
    message: str
    rule_id: str
    suggestion: Optional[str] = None

class CodeAnalyzer:
    """Main code analyzer class"""
    
    def __init__(self):
        self.patterns = self._load_analysis_patterns()
        self.language_analyzers = {
            'Python': self._analyze_python,
            'C++': self._analyze_cpp,
            'Java': self._analyze_java,
            'JavaScript': self._analyze_javascript,
            'C': self._analyze_c
        }
    
    def _load_analysis_patterns(self) -> Dict[str, List[Dict]]:
        """Load analysis patterns for different languages"""
        return {
            'common': [
                {
                    'pattern': r'print\([^)]*\)',
                    'type': 'warning',
                    'message': 'Debug print statement found',
                    'suggestion': 'Remove or comment out debug statements before submission'
                },
                {
                    'pattern': r'// TODO|// FIXME|# TODO|# FIXME',
                    'type': 'info',
                    'message': 'TODO or FIXME comment found',
                    'suggestion': 'Complete the pending work before final submission'
                }
            ],
            'python': [
                {
                    'pattern': r'except:\s*$',
                    'type': 'error',
                    'message': 'Bare except clause - should specify exception type',
                    'suggestion': 'Use except Exception: or specific exception types'
                },
                {
                    'pattern': r'import \*',
                    'type': 'warning',
                    'message': 'Wildcard import detected',
                    'suggestion': 'Import specific modules or functions instead'
                },
                {
                    'pattern': r'eval\(',
                    'type': 'error',
                    'message': 'Use of eval() function - security risk',
                    'suggestion': 'Use safer alternatives like ast.literal_eval()'
                },
                {
                    'pattern': r'exec\(',
                    'type': 'error',
                    'message': 'Use of exec() function - security risk',
                    'suggestion': 'Avoid exec() and use proper function definitions'
                }
            ],
            'cpp': [
                {
                    'pattern': r'using namespace std;',
                    'type': 'warning',
                    'message': 'Using namespace std in global scope',
                    'suggestion': 'Use std:: prefix or using declarations in local scope'
                },
                {
                    'pattern': r'#include <bits/stdc\+\.h>',
                    'type': 'error',
                    'message': 'Non-standard header file',
                    'suggestion': 'Use standard headers like <iostream>, <vector>, etc.'
                },
                {
                    'pattern': r'scanf\(|gets\(',
                    'type': 'warning',
                    'message': 'Unsafe input function detected',
                    'suggestion': 'Use safer alternatives like std::cin or getline()'
                }
            ],
            'java': [
                {
                    'pattern': r'System\.out\.print',
                    'type': 'warning',
                    'message': 'Debug print statement found',
                    'suggestion': 'Remove or use proper logging framework'
                },
                {
                    'pattern': r'\.equals\(""\)',
                    'type': 'warning',
                    'message': 'Comparing with empty string',
                    'suggestion': 'Use string.isEmpty() instead'
                }
            ],
            'javascript': [
                {
                    'pattern': r'var\s+',
                    'type': 'warning',
                    'message': 'Use of var keyword',
                    'suggestion': 'Use let or const instead for better scope control'
                },
                {
                    'pattern': r'==\s*[^=]',
                    'type': 'warning',
                    'message': 'Use of == instead of ===',
                    'suggestion': 'Use === for strict equality comparison'
                },
                {
                    'pattern': r'console\.log',
                    'type': 'warning',
                    'message': 'Console log statement found',
                    'suggestion': 'Remove debug console.log statements'
                }
            ],
            'c': [
                {
                    'pattern': r'scanf\(|gets\(|strcpy\(|strcat\(',
                    'type': 'error',
                    'message': 'Unsafe C function detected',
                    'suggestion': 'Use safer alternatives like scanf_s, fgets, strcpy_s, etc.'
                },
                {
                    'pattern': r'char\s+\w+\[\s*\d*\s*\]\s*;',
                    'type': 'warning',
                    'message': 'Fixed-size character array',
                    'suggestion': 'Ensure proper buffer size or use dynamic allocation'
                }
            ]
        }
    
    def analyze_code(self, code: str, language: str) -> Dict[str, Any]:
        """
        Analyze code and return comprehensive results
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            Dictionary containing analysis results
        """
        results = {
            'debug': {'errors': [], 'warnings': [], 'info': []},
            'suggestions': [],
            'metrics': {},
            'concepts': [],
            'quality_score': 0
        }
        
        # Get language-specific analyzer
        analyzer_func = self.language_analyzers.get(language, self._analyze_generic)
        
        # Perform language-specific analysis
        try:
            language_results = analyzer_func(code)
            results.update(language_results)
        except Exception as e:
            results['debug']['errors'].append({
                'line': 0,
                'message': f'Analysis error: {str(e)}',
                'type': 'system'
            })
        
        # Perform pattern-based analysis
        pattern_results = self._analyze_patterns(code, language)
        results['debug']['warnings'].extend(pattern_results['warnings'])
        results['debug']['info'].extend(pattern_results['info'])
        results['debug']['errors'].extend(pattern_results['errors'])
        
        # Calculate metrics
        results['metrics'] = self._calculate_metrics(code, language)
        
        # Generate suggestions
        results['suggestions'] = self._generate_suggestions(results, language)
        
        # Calculate quality score
        results['quality_score'] = self._calculate_quality_score(results)
        
        return results
    
    def _analyze_python(self, code: str) -> Dict[str, Any]:
        """Analyze Python code"""
        results = {
            'debug': {'errors': [], 'warnings': [], 'info': []},
            'concepts': []
        }
        
        try:
            # Parse AST to check syntax
            tree = ast.parse(code)
            
            # Analyze AST for common issues
            for node in ast.walk(tree):
                # Check for unused imports
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        if not self._is_import_used(code, alias.name):
                            results['debug']['warnings'].append({
                                'line': node.lineno,
                                'message': f'Unused import: {alias.name}',
                                'type': 'unused_import'
                            })
                
                # Check for complex functions
                if isinstance(node, ast.FunctionDef):
                    complexity = self._calculate_complexity(node)
                    if complexity > 10:
                        results['debug']['warnings'].append({
                            'line': node.lineno,
                            'message': f'Function {node.name} has high complexity ({complexity})',
                            'type': 'high_complexity'
                        })
                
                # Identify concepts
                if isinstance(node, ast.ClassDef):
                    results['concepts'].append('Object-Oriented Programming')
                elif isinstance(node, (ast.ListComp, ast.DictComp, ast.SetComp)):
                    results['concepts'].append('List Comprehension')
                elif isinstance(node, ast.Lambda):
                    results['concepts'].append('Lambda Functions')
                
        except SyntaxError as e:
            results['debug']['errors'].append({
                'line': e.lineno or 0,
                'message': f'Syntax Error: {e.msg}',
                'type': 'syntax'
            })
        
        return results
    
    def _analyze_cpp(self, code: str) -> Dict[str, Any]:
        """Analyze C++ code"""
        results = {
            'debug': {'errors': [], 'warnings': [], 'info': []},
            'concepts': []
        }
        
        # Check for common C++ patterns
        if re.search(r'class\s+\w+|struct\s+\w+', code):
            results['concepts'].append('Object-Oriented Programming')
        
        if re.search(r'template\s*<', code):
            results['concepts'].append('Templates')
        
        if re.search(r'std::vector|std::map|std::set', code):
            results['concepts'].append('STL Containers')
        
        if re.search(r'\*|\&', code):
            results['concepts'].append('Pointers and References')
        
        # Check for missing includes
        if re.search(r'cout|cin|endl', code) and not re.search(r'#include\s*<iostream>', code):
            results['debug']['errors'].append({
                'line': 0,
                'message': 'Missing #include <iostream> for cout/cin',
                'type': 'missing_include'
            })
        
        return results
    
    def _analyze_java(self, code: str) -> Dict[str, Any]:
        """Analyze Java code"""
        results = {
            'debug': {'errors': [], 'warnings': [], 'info': []},
            'concepts': []
        }
        
        # Check for Java-specific patterns
        if re.search(r'class\s+\w+', code):
            results['concepts'].append('Object-Oriented Programming')
        
        if re.search(r'interface\s+\w+', code):
            results['concepts'].append('Interfaces')
        
        if re.search(r'extends|implements', code):
            results['concepts'].append('Inheritance')
        
        if re.search(r'try\s*{|catch\s*\(', code):
            results['concepts'].append('Exception Handling')
        
        # Check for main method
        if not re.search(r'public\s+static\s+void\s+main', code):
            results['debug']['info'].append({
                'line': 0,
                'message': 'No main method found - this might be a utility class',
                'type': 'no_main'
            })
        
        return results
    
    def _analyze_javascript(self, code: str) -> Dict[str, Any]:
        """Analyze JavaScript code"""
        results = {
            'debug': {'errors': [], 'warnings': [], 'info': []},
            'concepts': []
        }
        
        # Check for JavaScript patterns
        if re.search(r'function\s+\w+|=>', code):
            results['concepts'].append('Functions')
        
        if re.search(r'const\s+\w+\s*=|let\s+\w+\s*=', code):
            results['concepts'].append('Variable Declaration')
        
        if re.search(r'\.then\(|\.catch\(', code):
            results['concepts'].append('Promises')
        
        if re.search(r'async\s+|await\s+', code):
            results['concepts'].append('Async/Await')
        
        return results
    
    def _analyze_c(self, code: str) -> Dict[str, Any]:
        """Analyze C code"""
        results = {
            'debug': {'errors': [], 'warnings': [], 'info': []},
            'concepts': []
        }
        
        # Check for C patterns
        if re.search(r'#include\s*<stdio\.h>', code):
            results['concepts'].append('Standard Input/Output')
        
        if re.search(r'#include\s*<stdlib\.h>', code):
            results['concepts'].append('Memory Allocation')
        
        if re.search(r'malloc\s*\(|calloc\s*\(|realloc\s*\(', code):
            results['concepts'].append('Dynamic Memory Allocation')
        
        if re.search(r'\*|\&', code):
            results['concepts'].append('Pointers')
        
        # Check for main function
        if not re.search(r'int\s+main\s*\(', code):
            results['debug']['errors'].append({
                'line': 0,
                'message': 'Missing main function',
                'type': 'no_main'
            })
        
        return results
    
    def _analyze_generic(self, code: str) -> Dict[str, Any]:
        """Generic code analysis for unsupported languages"""
        return {
            'debug': {'errors': [], 'warnings': [], 'info': []},
            'concepts': []
        }
    
    def _analyze_patterns(self, code: str, language: str) -> Dict[str, List[Dict]]:
        """Analyze code using regex patterns"""
        results = {'errors': [], 'warnings': [], 'info': []}
        
        # Get patterns for this language
        patterns = []
        patterns.extend(self.patterns.get('common', []))
        patterns.extend(self.patterns.get(language.lower(), []))
        
        lines = code.split('\n')
        
        for pattern_info in patterns:
            pattern = pattern_info['pattern']
            severity = pattern_info['type']
            
            for line_num, line in enumerate(lines, 1):
                if re.search(pattern, line, re.IGNORECASE):
                    issue = {
                        'line': line_num,
                        'message': pattern_info['message'],
                        'type': pattern_info.get('rule_id', severity),
                        'suggestion': pattern_info.get('suggestion', '')
                    }
                    results[severity].append(issue)
        
        return results
    
    def _calculate_metrics(self, code: str, language: str) -> Dict[str, Any]:
        """Calculate code metrics"""
        lines = code.split('\n')
        
        metrics = {
            'total_lines': len(lines),
            'code_lines': len([line for line in lines if line.strip() and not line.strip().startswith('//') and not line.strip().startswith('#')]),
            'comment_lines': len([line for line in lines if line.strip().startswith('//') or line.strip().startswith('#')]),
            'blank_lines': len([line for line in lines if not line.strip()]),
            'functions': 0,
            'classes': 0,
            'complexity_score': 0
        }
        
        # Language-specific metrics
        if language == 'Python':
            metrics['functions'] = len(re.findall(r'def\s+\w+', code))
            metrics['classes'] = len(re.findall(r'class\s+\w+', code))
        elif language in ['C++', 'Java']:
            metrics['functions'] = len(re.findall(r'\w+\s+\w+\s*\([^)]*\)\s*{', code))
            metrics['classes'] = len(re.search(r'class\s+\w+', code) or [])
        elif language == 'JavaScript':
            metrics['functions'] = len(re.findall(r'function\s+\w+|\w+\s*=>', code))
        
        # Calculate complexity (simplified)
        metrics['complexity_score'] = len(re.findall(r'\bif\b|\bwhile\b|\bfor\b|\belse\b', code))
        
        return metrics
    
    def _generate_suggestions(self, results: Dict[str, Any], language: str) -> List[Dict]:
        """Generate improvement suggestions based on analysis"""
        suggestions = []
        metrics = results.get('metrics', {})
        
        # Code length suggestions
        if metrics.get('total_lines', 0) > 200:
            suggestions.append({
                'title': 'Consider Breaking Down Large Code',
                'description': 'Your code is quite long. Consider breaking it into smaller functions or classes for better readability and maintainability.',
                'example': self._get_example_for_modularization(language)
            })
        
        # Comment suggestions
        code_lines = metrics.get('code_lines', 0)
        comment_lines = metrics.get('comment_lines', 0)
        
        if code_lines > 0 and comment_lines / code_lines < 0.1:
            suggestions.append({
                'title': 'Add More Comments',
                'description': 'Your code could benefit from more comments to explain complex logic and improve readability.',
                'example': self._get_comment_example(language)
            })
        
        # Function complexity suggestions
        if metrics.get('complexity_score', 0) > 15:
            suggestions.append({
                'title': 'Reduce Function Complexity',
                'description': 'Consider breaking down complex functions into smaller, more focused functions.',
                'example': self._get_complexity_example(language)
            })
        
        # Language-specific suggestions
        if language == 'Python':
            suggestions.extend(self._get_python_suggestions(results))
        elif language == 'C++':
            suggestions.extend(self._get_cpp_suggestions(results))
        elif language == 'Java':
            suggestions.extend(self._get_java_suggestions(results))
        
        return suggestions
    
    def _calculate_quality_score(self, results: Dict[str, Any]) -> int:
        """Calculate overall code quality score (0-100)"""
        score = 100
        
        # Deduct points for errors
        errors = len(results.get('debug', {}).get('errors', []))
        score -= errors * 20
        
        # Deduct points for warnings
        warnings = len(results.get('debug', {}).get('warnings', []))
        score -= warnings * 10
        
        # Bonus points for good practices
        metrics = results.get('metrics', {})
        if metrics.get('comment_lines', 0) > 0:
            score += 5
        
        if metrics.get('functions', 0) > 0:
            score += 5
        
        # Ensure score is within bounds
        return max(0, min(100, score))
    
    def _is_import_used(self, code: str, import_name: str) -> bool:
        """Check if an import is actually used in the code"""
        # Simple check - could be improved with AST analysis
        return import_name.split('.')[0] in code
    
    def _calculate_complexity(self, node) -> int:
        """Calculate cyclomatic complexity of an AST node"""
        complexity = 1  # Base complexity
        
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.With)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
        
        return complexity
    
    def _get_example_for_modularization(self, language: str) -> str:
        """Get example code for modularization"""
        examples = {
            'Python': '''
# Instead of one long function:
def process_data():
    # 100 lines of code
    pass

# Break it down:
def load_data():
    # 20 lines
    pass

def clean_data():
    # 30 lines
    pass

def analyze_data():
    # 50 lines
    pass
''',
            'C++': '''
// Instead of one long function:
void processData() {
    // 100 lines of code
}

// Break it down:
void loadData() {
    // 20 lines
}

void cleanData() {
    // 30 lines
}

void analyzeData() {
    // 50 lines
}
'''
        }
        return examples.get(language, '# Break down large functions into smaller ones')
    
    def _get_comment_example(self, language: str) -> str:
        """Get example for adding comments"""
        examples = {
            'Python': '''
# Good commenting example
def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.
    
    Args:
        numbers: List of numerical values
        
    Returns:
        float: The average value
    """
    if not numbers:  # Handle empty list
        return 0.0
    
    total = sum(numbers)
    return total / len(numbers)
''',
            'C++': '''
// Good commenting example
double calculateAverage(const vector<double>& numbers) {
    // Calculate the average of a list of numbers
    // Returns 0.0 for empty list
    
    if (numbers.empty()) {
        return 0.0;
    }
    
    double sum = 0.0;
    for (double num : numbers) {
        sum += num;
    }
    
    return sum / numbers.size();
}
'''
        }
        return examples.get(language, '# Add meaningful comments to explain your code')
    
    def _get_complexity_example(self, language: str) -> str:
        """Get example for reducing complexity"""
        return '''
# Complex function with nested conditions
def process_user(user):
    if user:
        if user.is_active:
            if user.has_permission:
                if user.is_verified:
                    return "Access granted"
                else:
                    return "User not verified"
            else:
                return "No permission"
        else:
            return "User inactive"
    else:
        return "Invalid user"

# Simplified with early returns
def process_user(user):
    if not user:
        return "Invalid user"
    
    if not user.is_active:
        return "User inactive"
    
    if not user.has_permission:
        return "No permission"
    
    if not user.is_verified:
        return "User not verified"
    
    return "Access granted"
'''
    
    def _get_python_suggestions(self, results: Dict[str, Any]) -> List[Dict]:
        """Get Python-specific suggestions"""
        suggestions = []
        
        # Check for list comprehensions
        code = results.get('original_code', '')
        if 'for' in code and 'append' in code:
            suggestions.append({
                'title': 'Use List Comprehensions',
                'description': 'Consider using list comprehensions for more Pythonic code.',
                'example': '''
# Instead of:
squares = []
for i in range(10):
    squares.append(i * i)

# Use:
squares = [i * i for i in range(10)]
'''
            })
        
        return suggestions
    
    def _get_cpp_suggestions(self, results: Dict[str, Any]) -> List[Dict]:
        """Get C++-specific suggestions"""
        suggestions = []
        
        suggestions.append({
            'title': 'Use Range-Based For Loops',
            'description': 'Modern C++ supports range-based for loops for cleaner code.',
            'example': '''
// Instead of:
for (int i = 0; i < vec.size(); ++i) {
    std::cout << vec[i] << std::endl;
}

// Use:
for (const auto& item : vec) {
    std::cout << item << std::endl;
}
'''
        })
        
        return suggestions
    
    def _get_java_suggestions(self, results: Dict[str, Any]) -> List[Dict]:
        """Get Java-specific suggestions"""
        suggestions = []
        
        suggestions.append({
            'title': 'Use Enhanced For Loops',
            'description': 'Java supports enhanced for loops for cleaner iteration.',
            'example': '''
// Instead of:
for (int i = 0; i < list.size(); i++) {
    System.out.println(list.get(i));
}

// Use:
for (String item : list) {
    System.out.println(item);
}
'''
        })
        
        return suggestions

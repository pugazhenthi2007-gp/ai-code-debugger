"""
Test suite for Code Analyzer module
"""

import unittest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from core.code_analyzer import CodeAnalyzer

class TestCodeAnalyzer(unittest.TestCase):
    """Test cases for CodeAnalyzer class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.analyzer = CodeAnalyzer()
    
    def test_python_syntax_error(self):
        """Test Python syntax error detection"""
        code = """
def test_function(
    print("Missing closing parenthesis")
"""
        results = self.analyzer.analyze_code(code, 'Python')
        
        # Should detect syntax error
        self.assertGreater(len(results['debug']['errors']), 0)
        self.assertEqual(results['debug']['errors'][0]['type'], 'syntax')
    
    def test_python_import_analysis(self):
        """Test Python import analysis"""
        code = """
import os
import sys
import math

def test():
    print(os.getcwd())
"""
        results = self.analyzer.analyze_code(code, 'Python')
        
        # Should detect unused import (math)
        unused_imports = [w for w in results['debug']['warnings'] if w['type'] == 'unused_import']
        self.assertGreater(len(unused_imports), 0)
    
    def test_cpp_include_analysis(self):
        """Test C++ include analysis"""
        code = """
#include <iostream>
using namespace std;

int main() {
    cout << "Hello World" << endl;
    return 0;
}
"""
        results = self.analyzer.analyze_code(code, 'C++')
        
        # Should identify OOP concepts and STL
        self.assertIn('STL Containers', results.get('concepts', []))
    
    def test_java_class_detection(self):
        """Test Java class detection"""
        code = """
public class TestClass {
    public static void main(String[] args) {
        System.out.println("Hello");
    }
}
"""
        results = self.analyzer.analyze_code(code, 'Java')
        
        # Should identify OOP concepts
        self.assertIn('Object-Oriented Programming', results.get('concepts', []))
    
    def test_javascript_var_warning(self):
        """Test JavaScript var warning"""
        code = """
var x = 10;
var y = 20;
console.log(x + y);
"""
        results = self.analyzer.analyze_code(code, 'JavaScript')
        
        # Should warn about var usage
        var_warnings = [w for w in results['debug']['warnings'] if 'var' in w['message']]
        self.assertGreater(len(var_warnings), 0)
    
    def test_code_metrics(self):
        """Test code metrics calculation"""
        code = """
def func1():
    return 1

def func2():
    if True:
        return 2
"""
        results = self.analyzer.analyze_code(code, 'Python')
        metrics = results.get('metrics', {})
        
        # Should count functions correctly
        self.assertEqual(metrics['functions'], 2)
        self.assertGreater(metrics['total_lines'], 0)
    
    def test_quality_score(self):
        """Test quality score calculation"""
        # Good code
        good_code = """
def add(a, b):
    \"\"\"Add two numbers\"\"\"
    return a + b
"""
        # Bad code
        bad_code = """
def test():
    except:
        pass
"""
        
        good_results = self.analyzer.analyze_code(good_code, 'Python')
        bad_results = self.analyzer.analyze_code(bad_code, 'Python')
        
        # Good code should have higher score
        self.assertGreater(good_results['quality_score'], bad_results['quality_score'])
    
    def test_suggestions_generation(self):
        """Test improvement suggestions generation"""
        # Long code without comments
        long_code = "\n".join([f"print({i})" for i in range(50)])
        results = self.analyzer.analyze_code(long_code, 'Python')
        
        # Should suggest breaking down code
        suggestions = results.get('suggestions', [])
        self.assertGreater(len(suggestions), 0)

if __name__ == '__main__':
    unittest.main()

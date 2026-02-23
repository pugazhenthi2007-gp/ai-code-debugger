"""
Test suite for Explanation Engine module
"""

import unittest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from core.explanation_engine import ExplanationEngine

class TestExplanationEngine(unittest.TestCase):
    """Test cases for ExplanationEngine class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.engine = ExplanationEngine()
    
    def test_python_code_explanation(self):
        """Test Python code explanation generation"""
        code = """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
"""
        analysis_results = {
            'concepts': ['Recursion'],
            'metrics': {'functions': 1, 'total_lines': 5}
        }
        
        explanation = self.engine.explain_code(code, 'Python', analysis_results)
        
        # Should contain HTML structure
        self.assertIn('<html>', explanation)
        self.assertIn('Code Explanation', explanation)
        self.assertIn('Recursion', explanation)
    
    def test_cpp_code_explanation(self):
        """Test C++ code explanation generation"""
        code = """
#include <iostream>
using namespace std;

int main() {
    cout << "Hello World" << endl;
    return 0;
}
"""
        analysis_results = {
            'concepts': ['Standard Input/Output'],
            'metrics': {'functions': 1, 'total_lines': 6}
        }
        
        explanation = self.engine.explain_code(code, 'C++', analysis_results)
        
        # Should contain HTML structure
        self.assertIn('<html>', explanation)
        self.assertIn('C++', explanation)
    
    def test_java_code_explanation(self):
        """Test Java code explanation generation"""
        code = """
public class Test {
    public static void main(String[] args) {
        System.out.println("Hello");
    }
}
"""
        analysis_results = {
            'concepts': ['Object-Oriented Programming'],
            'metrics': {'classes': 1, 'total_lines': 5}
        }
        
        explanation = self.engine.explain_code(code, 'Java', analysis_results)
        
        # Should contain HTML structure
        self.assertIn('<html>', explanation)
        self.assertIn('Java', explanation)
        self.assertIn('Object-Oriented Programming', explanation)
    
    def test_javascript_code_explanation(self):
        """Test JavaScript code explanation generation"""
        code = """
const x = 10;
let y = 20;
console.log(x + y);
"""
        analysis_results = {
            'concepts': ['Variable Declaration'],
            'metrics': {'total_lines': 3}
        }
        
        explanation = self.engine.explain_code(code, 'JavaScript', analysis_results)
        
        # Should contain HTML structure
        self.assertIn('<html>', explanation)
        self.assertIn('JavaScript', explanation)
    
    def test_c_code_explanation(self):
        """Test C code explanation generation"""
        code = """
#include <stdio.h>

int main() {
    printf("Hello World\\n");
    return 0;
}
"""
        analysis_results = {
            'concepts': ['Standard Input/Output'],
            'metrics': {'functions': 1, 'total_lines': 5}
        }
        
        explanation = self.engine.explain_code(code, 'C', analysis_results)
        
        # Should contain HTML structure
        self.assertIn('<html>', explanation)
        self.assertIn('C', explanation)
    
    def test_learning_resources_generation(self):
        """Test learning resources generation"""
        concepts = ['Recursion', 'Object-Oriented Programming']
        resources = self.engine.get_learning_resources('Python', concepts)
        
        # Should contain HTML structure
        self.assertIn('<html>', resources)
        self.assertIn('Learning Resources', resources)
        self.assertIn('Online Resources', resources)
        self.assertIn('Indian-Specific Resources', resources)
    
    def test_code_purpose_analysis(self):
        """Test code purpose analysis"""
        # Test print statement detection
        print_code = "print('Hello World')"
        purpose = self.engine._analyze_code_purpose(print_code, 'Python')
        self.assertEqual(purpose, "Output/Display operations")
        
        # Test sorting detection
        sort_code = "array.sort()"
        purpose = self.engine._analyze_code_purpose(sort_code, 'JavaScript')
        self.assertEqual(purpose, "Sorting algorithm")
        
        # Test input detection
        input_code = "cin >> x"
        purpose = self.engine._analyze_code_purpose(input_code, 'C++')
        self.assertEqual(purpose, "Input operations")
    
    def test_important_lines_identification(self):
        """Test important lines identification"""
        code = """
def test():
    if True:
        for i in range(10):
            print(i)
    return None
"""
        lines = code.split('\n')
        important_lines = self.engine._identify_important_lines(lines, 'Python')
        
        # Should identify function definition
        func_lines = [line for line in important_lines if 'Function definition' in line['explanation']]
        self.assertGreater(len(func_lines), 0)
        
        # Should identify if statement
        if_lines = [line for line in important_lines if 'Conditional statement' in line['explanation']]
        self.assertGreater(len(if_lines), 0)
        
        # Should identify for loop
        for_lines = [line for line in important_lines if 'For loop' in line['explanation']]
        self.assertGreater(len(for_lines), 0)
    
    def test_best_practices_generation(self):
        """Test best practices generation"""
        analysis_results = {'metrics': {}}
        practices = self.engine._get_best_practices('Python', analysis_results)
        
        # Should return list of practices
        self.assertIsInstance(practices, list)
        self.assertGreater(len(practices), 0)
        
        # Each practice should have title and description
        for practice in practices:
            self.assertIn('title', practice)
            self.assertIn('description', practice)
    
    def test_concept_explanations(self):
        """Test concept explanations availability"""
        concepts_db = self.engine.concepts_db
        
        # Should have key concepts
        self.assertIn('Object-Oriented Programming', concepts_db)
        self.assertIn('Recursion', concepts_db)
        self.assertIn('Pointers and References', concepts_db)
        
        # Each concept should have required fields
        for concept_name, concept in concepts_db.items():
            self.assertIsNotNone(concept.name)
            self.assertIsNotNone(concept.definition)
            self.assertIsNotNone(concept.importance)
            self.assertIsInstance(concept.related_topics, list)

if __name__ == '__main__':
    unittest.main()

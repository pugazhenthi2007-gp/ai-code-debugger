"""
Explanation Engine for AI Code Debugger + Explainer
Provides detailed code explanations and learning resources
"""

import re
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class ConceptExplanation:
    """Represents a programming concept explanation"""
    name: str
    definition: str
    example: str
    importance: str
    related_topics: List[str]

class ExplanationEngine:
    """Main explanation engine class"""
    
    def __init__(self):
        self.concepts_db = self._load_concepts_database()
        self.resources_db = self._load_resources_database()
    
    def _load_concepts_database(self) -> Dict[str, ConceptExplanation]:
        """Load programming concepts database"""
        return {
            'Object-Oriented Programming': ConceptExplanation(
                name='Object-Oriented Programming (OOP)',
                definition='A programming paradigm based on "objects" which contain data and code.',
                example='''
class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number
    
    def display_info(self):
        print(f"Name: {self.name}, Roll: {self.roll_number}")

# Create object
student1 = Student("Rahul", "CS101")
student1.display_info()
''',
                importance='Essential for modern software development and engineering courses',
                related_topics=['Classes', 'Objects', 'Inheritance', 'Polymorphism', 'Encapsulation']
            ),
            'Pointers and References': ConceptExplanation(
                name='Pointers and References',
                definition='Variables that store memory addresses of other variables.',
                example='''
int x = 10;
int* ptr = &x;  // Pointer to x
int& ref = x;   // Reference to x

cout << *ptr;  // Prints 10
cout << ref;   // Prints 10
''',
                importance='Critical for understanding memory management in C/C++',
                related_topics=['Memory Management', 'Dynamic Allocation', 'Arrays', 'Functions']
            ),
            'List Comprehension': ConceptExplanation(
                name='List Comprehension',
                definition='A concise way to create lists in Python using expressions.',
                example='''
# Traditional way
squares = []
for i in range(10):
    squares.append(i * i)

# List comprehension
squares = [i * i for i in range(10)]

# With condition
even_squares = [i * i for i in range(10) if i % 2 == 0]
''',
                importance='Pythonic way to write cleaner, more efficient code',
                related_topics=['Lists', 'Loops', 'Conditional Statements', 'Functional Programming']
            ),
            'Exception Handling': ConceptExplanation(
                name='Exception Handling',
                definition='A mechanism to handle runtime errors and exceptional situations.',
                example='''
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    print("Cleanup code here")
''',
                importance='Essential for writing robust and error-free programs',
                related_topics=['Try-Catch Blocks', 'Error Types', 'Debugging', 'Program Flow']
            ),
            'Recursion': ConceptExplanation(
                name='Recursion',
                definition='A function that calls itself to solve problems by breaking them down.',
                example='''
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # Output: 120
''',
                importance='Important problem-solving technique in computer science',
                related_topics=['Base Case', 'Stack Memory', 'Mathematical Induction', 'Tree Traversal']
            ),
            'Dynamic Memory Allocation': ConceptExplanation(
                name='Dynamic Memory Allocation',
                definition='Allocating memory at runtime using heap memory.',
                example='''
// C++ example
int* arr = new int[10];  // Allocate array
delete[] arr;           // Deallocate

// C example
int* arr = (int*)malloc(10 * sizeof(int));
free(arr);
''',
                importance='Essential for efficient memory usage in system programming',
                related_topics=['Heap vs Stack', 'Memory Leaks', 'Pointers', 'Data Structures']
            )
        }
    
    def _load_resources_database(self) -> Dict[str, Dict[str, List[str]]]:
        """Load learning resources database"""
        return {
            'Python': {
                'beginner': [
                    'https://www.w3schools.com/python/',
                    'https://docs.python.org/3/tutorial/',
                    'https://www.geeksforgeeks.org/python-programming-language/',
                    'https://www.tutorialspoint.com/python/'
                ],
                'intermediate': [
                    'https://realpython.com/',
                    'https://docs.python.org/3/library/',
                    'https://www.geeksforgeeks.org/python-programming-examples/',
                    'https://www.hackerrank.com/domains/python'
                ],
                'advanced': [
                    'https://www.python.org/dev/peps/',
                    'https://realpython.com/tutorials/advanced/',
                    'https://www.geeksforgeeks.org/advanced-python-programs/',
                    'https://leetcode.com/tag/python/'
                ],
                'indian_specific': [
                    'https://nptel.ac.in/courses/106/106/106106144/',
                    'https://www.youtube.com/c/CodeWithHarry',
                    'https://www.youtube.com/c/Telusko',
                    'https://www.guvi.in/courses/python/'
                ]
            },
            'C++': {
                'beginner': [
                    'https://www.w3schools.com/cpp/',
                    'https://www.geeksforgeeks.org/cpp/',
                    'https://www.tutorialspoint.com/cplusplus/',
                    'https://www.learncpp.com/'
                ],
                'intermediate': [
                    'https://www.cplusplus.com/reference/',
                    'https://www.geeksforgeeks.org/cpp-programs/',
                    'https://www.hackerrank.com/domains/cpp/',
                    'https://www.codechef.com/learn/cpp'
                ],
                'advanced': [
                    'https://isocpp.org/',
                    'https://www.geeksforgeeks.org/stl-tutorial/',
                    'https://www.topcoder.com/community/competitive-programming/tutorials/',
                    'https://leetcode.com/tag/cpp/'
                ],
                'indian_specific': [
                    'https://nptel.ac.in/courses/106/106/106106182/',
                    'https://www.youtube.com/c/CodeWithHarry',
                    'https://www.youtube.com/c/LoveExtCode',
                    'https://www.guvi.in/courses/cpp/'
                ]
            },
            'Java': {
                'beginner': [
                    'https://www.w3schools.com/java/',
                    'https://www.geeksforgeeks.org/java/',
                    'https://www.tutorialspoint.com/java/',
                    'https://docs.oracle.com/javase/tutorial/'
                ],
                'intermediate': [
                    'https://docs.oracle.com/javase/8/docs/api/',
                    'https://www.geeksforgeeks.org/java-programs/',
                    'https://www.hackerrank.com/domains/java/',
                    'https://www.codechef.com/learn/java'
                ],
                'advanced': [
                    'https://spring.io/',
                    'https://dzone.com/java',
                    'https://www.baeldung.com/java',
                    'https://leetcode.com/tag/java/'
                ],
                'indian_specific': [
                    'https://nptel.ac.in/courses/106/106/106106106/',
                    'https://www.youtube.com/c/Telusko',
                    'https://www.youtube.com/c/KunalKushwaha',
                    'https://www.guvi.in/courses/java/'
                ]
            },
            'JavaScript': {
                'beginner': [
                    'https://www.w3schools.com/js/',
                    'https://developer.mozilla.org/en-US/docs/Web/JavaScript',
                    'https://www.geeksforgeeks.org/javascript/',
                    'https://www.javascripttutorial.net/'
                ],
                'intermediate': [
                    'https://eloquentjavascript.net/',
                    'https://javascript.info/',
                    'https://www.geeksforgeeks.org/javascript-examples/',
                    'https://www.hackerrank.com/domains/javascript/'
                ],
                'advanced': [
                    'https://github.com/getify/You-Dont-Know-JS',
                    'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference',
                    'https://leetcode.com/tag/javascript/',
                    'https://www.codewars.com/?language=javascript'
                ],
                'indian_specific': [
                    'https://www.youtube.com/c/CodeWithHarry',
                    'https://www.youtube.com/c/ApnaCollege',
                    'https://www.guvi.in/courses/web-development/',
                    'https://www.codingninjas.com/studio/library/javascript'
                ]
            },
            'C': {
                'beginner': [
                    'https://www.w3schools.com/c/',
                    'https://www.geeksforgeeks.org/c-language/',
                    'https://www.tutorialspoint.com/cprogramming/',
                    'https://www.learn-c.org/'
                ],
                'intermediate': [
                    'https://www.gnu.org/software/libc/manual/',
                    'https://www.geeksforgeeks.org/c-programs/',
                    'https://www.hackerrank.com/domains/c/',
                    'https://www.codechef.com/learn/c'
                ],
                'advanced': [
                    'https://www.cs.cmu.edu/~fp/courses/15122-f13/lectures/08-pointers.pdf',
                    'https://leetcode.com/tag/c/',
                    'https://www.topcoder.com/community/competitive-programming/tutorials/',
                    'https://www.geeksforgeeks.org/data-structures/'
                ],
                'indian_specific': [
                    'https://nptel.ac.in/courses/106/106/106106106/',
                    'https://www.youtube.com/c/CodeWithHarry',
                    'https://www.youtube.com/c/GateSmashers',
                    'https://www.guvi.in/courses/c-programming/'
                ]
            }
        }
    
    def explain_code(self, code: str, language: str, analysis_results: Dict[str, Any]) -> str:
        """
        Generate comprehensive code explanation
        
        Args:
            code: Source code to explain
            language: Programming language
            analysis_results: Results from code analysis
            
        Returns:
            HTML-formatted explanation
        """
        html = "<html><body style='font-family: Arial, sans-serif; line-height: 1.6;'>"
        html += "<h2>📚 Code Explanation</h2>"
        
        # Overview section
        html += self._generate_overview(code, language, analysis_results)
        
        # Line-by-line explanation
        html += self._generate_line_explanation(code, language)
        
        # Concepts explanation
        concepts = analysis_results.get('concepts', [])
        if concepts:
            html += self._generate_concepts_explanation(concepts)
        
        # Best practices
        html += self._generate_best_practices(language, analysis_results)
        
        html += "</body></html>"
        return html
    
    def _generate_overview(self, code: str, language: str, analysis_results: Dict[str, Any]) -> str:
        """Generate overview section"""
        html = "<div style='background-color: #e8f4fd; padding: 15px; border-radius: 5px; margin: 10px 0;'>"
        html += "<h3>📋 Overview</h3>"
        
        metrics = analysis_results.get('metrics', {})
        lines = metrics.get('total_lines', 0)
        functions = metrics.get('functions', 0)
        classes = metrics.get('classes', 0)
        
        html += f"<p><strong>Language:</strong> {language}</p>"
        html += f"<p><strong>Code Length:</strong> {lines} lines</p>"
        
        if functions > 0:
            html += f"<p><strong>Functions:</strong> {functions}</p>"
        
        if classes > 0:
            html += f"<p><strong>Classes:</strong> {classes}</p>"
        
        # Purpose analysis
        purpose = self._analyze_code_purpose(code, language)
        html += f"<p><strong>Purpose:</strong> {purpose}</p>"
        
        html += "</div>"
        return html
    
    def _generate_line_explanation(self, code: str, language: str) -> str:
        """Generate line-by-line explanation"""
        html = "<h3>🔍 Code Breakdown</h3>"
        
        lines = code.split('\n')
        important_lines = self._identify_important_lines(lines, language)
        
        for line_info in important_lines:
            line_num = line_info['line']
            line_content = line_info['content']
            explanation = line_info['explanation']
            
            html += f"<div style='margin: 15px 0; padding: 10px; background-color: #f8f9fa; border-left: 4px solid #007acc;'>"
            html += f"<strong>Line {line_num}:</strong> <code>{line_content}</code><br>"
            html += f"<em>{explanation}</em>"
            html += "</div>"
        
        return html
    
    def _generate_concepts_explanation(self, concepts: List[str]) -> str:
        """Generate concepts explanation section"""
        html = "<h3>🧠 Programming Concepts Used</h3>"
        
        for concept in concepts:
            if concept in self.concepts_db:
                concept_info = self.concepts_db[concept]
                html += f"<div style='margin: 15px 0; padding: 15px; background-color: #fff3cd; border-radius: 5px;'>"
                html += f"<h4>{concept_info.name}</h4>"
                html += f"<p><strong>Definition:</strong> {concept_info.definition}</p>"
                html += f"<p><strong>Importance:</strong> {concept_info.importance}</p>"
                
                if concept_info.example:
                    html += f"<p><strong>Example:</strong></p>"
                    html += f"<pre style='background-color: #f8f9fa; padding: 10px; border-radius: 3px; overflow-x: auto;'>"
                    html += f"<code>{concept_info.example}</code></pre>"
                
                if concept_info.related_topics:
                    html += f"<p><strong>Related Topics:</strong> {', '.join(concept_info.related_topics)}</p>"
                
                html += "</div>"
        
        return html
    
    def _generate_best_practices(self, language: str, analysis_results: Dict[str, Any]) -> str:
        """Generate best practices section"""
        html = "<h3>✅ Best Practices</h3>"
        
        practices = self._get_best_practices(language, analysis_results)
        
        for practice in practices:
            html += f"<div style='margin: 10px 0; padding: 10px; background-color: #d4edda; border-radius: 5px;'>"
            html += f"<strong>✓ {practice['title']}</strong><br>"
            html += f"<em>{practice['description']}</em>"
            html += "</div>"
        
        return html
    
    def _analyze_code_purpose(self, code: str, language: str) -> str:
        """Analyze the purpose of the code"""
        code_lower = code.lower()
        
        # Check for common patterns
        if any(keyword in code_lower for keyword in ['print', 'cout', 'system.out.println']):
            return "Output/Display operations"
        elif any(keyword in code_lower for keyword in ['input', 'cin', 'scanner', 'scanf']):
            return "Input operations"
        elif any(keyword in code_lower for keyword in ['sort', 'bubble', 'quick', 'merge']):
            return "Sorting algorithm"
        elif any(keyword in code_lower for keyword in ['search', 'linear', 'binary']):
            return "Search algorithm"
        elif any(keyword in code_lower for keyword in ['factorial', 'fibonacci', 'prime']):
            return "Mathematical computation"
        elif any(keyword in code_lower for keyword in ['class', 'struct', 'object']):
            return "Object-oriented programming"
        elif any(keyword in code_lower for keyword in ['array', 'list', 'vector']):
            return "Data structure manipulation"
        else:
            return "General programming task"
    
    def _identify_important_lines(self, lines: List[str], language: str) -> List[Dict]:
        """Identify important lines that need explanation"""
        important_lines = []
        
        for i, line in enumerate(lines, 1):
            line_stripped = line.strip()
            if not line_stripped or line_stripped.startswith(('//', '#', '/*')):
                continue
            
            # Check for important patterns
            importance_patterns = {
                'Python': [
                    (r'def\s+\w+', 'Function definition'),
                    (r'class\s+\w+', 'Class definition'),
                    (r'if\s+.*:', 'Conditional statement'),
                    (r'for\s+.*:', 'For loop'),
                    (r'while\s+.*:', 'While loop'),
                    (r'import\s+\w+', 'Import statement'),
                    (r'return\s+', 'Return statement')
                ],
                'C++': [
                    (r'int\s+main\s*\(', 'Main function'),
                    (r'#include\s*<', 'Include directive'),
                    (r'for\s*\(', 'For loop'),
                    (r'if\s*\(', 'Conditional statement'),
                    (r'while\s*\(', 'While loop'),
                    (r'class\s+\w+', 'Class definition'),
                    (r'return\s+', 'Return statement')
                ],
                'Java': [
                    (r'public\s+class\s+\w+', 'Public class'),
                    (r'public\s+static\s+void\s+main', 'Main method'),
                    (r'public\s+\w+\s+\w+\s*\(', 'Public method'),
                    (r'if\s*\(', 'Conditional statement'),
                    (r'for\s*\(', 'For loop'),
                    (r'while\s*\(', 'While loop')
                ],
                'JavaScript': [
                    (r'function\s+\w+', 'Function declaration'),
                    (r'const\s+\w+', 'Constant declaration'),
                    (r'let\s+\w+', 'Variable declaration'),
                    (r'if\s*\(', 'Conditional statement'),
                    (r'for\s*\(', 'For loop'),
                    (r'while\s*\(', 'While loop')
                ],
                'C': [
                    (r'int\s+main\s*\(', 'Main function'),
                    (r'#include\s*<', 'Include directive'),
                    (r'for\s*\(', 'For loop'),
                    (r'if\s*\(', 'Conditional statement'),
                    (r'while\s*\(', 'While loop'),
                    (r'struct\s+\w+', 'Structure definition')
                ]
            }
            
            patterns = importance_patterns.get(language, importance_patterns['Python'])
            
            for pattern, explanation in patterns:
                if re.search(pattern, line_stripped):
                    important_lines.append({
                        'line': i,
                        'content': line_stripped,
                        'explanation': explanation
                    })
                    break
        
        # Limit to most important lines (max 10)
        return important_lines[:10]
    
    def _get_best_practices(self, language: str, analysis_results: Dict[str, Any]) -> List[Dict]:
        """Get best practices for the language"""
        practices = []
        
        common_practices = [
            {
                'title': 'Use meaningful variable names',
                'description': 'Choose descriptive names that explain the purpose of variables'
            },
            {
                'title': 'Add comments to complex logic',
                'description': 'Explain the "why" behind complex algorithms or business logic'
            },
            {
                'title': 'Follow consistent indentation',
                'description': 'Use consistent spacing and indentation for better readability'
            },
            {
                'title': 'Handle errors gracefully',
                'description': 'Include proper error handling and validation'
            }
        ]
        
        language_specific = {
            'Python': [
                {
                    'title': 'Follow PEP 8 style guide',
                    'description': 'Adhere to Python\'s official style guidelines'
                },
                {
                    'title': 'Use list comprehensions',
                    'description': 'Prefer list comprehensions over map/filter for readability'
                }
            ],
            'C++': [
                {
                    'title': 'Use RAII principles',
                    'description': 'Resource Acquisition Is Initialization - manage resources automatically'
                },
                {
                    'title': 'Prefer smart pointers',
                    'description': 'Use unique_ptr and shared_ptr instead of raw pointers'
                }
            ],
            'Java': [
                {
                    'title': 'Follow naming conventions',
                    'description': 'Use CamelCase for classes, lowerCamelCase for methods and variables'
                },
                {
                    'title': 'Use interfaces',
                    'description': 'Program to interfaces, not implementations'
                }
            ],
            'JavaScript': [
                {
                    'title': 'Use const and let',
                    'description': 'Prefer const and let over var for better scoping'
                },
                {
                    'title': 'Use === instead of ==',
                    'description': 'Use strict equality to avoid type coercion issues'
                }
            ],
            'C': [
                {
                    'title': 'Always free allocated memory',
                    'description': 'Match every malloc/calloc with a corresponding free'
                },
                {
                    'title': 'Check return values',
                    'description': 'Always check return values from functions like malloc and fopen'
                }
            ]
        }
        
        practices.extend(common_practices)
        practices.extend(language_specific.get(language, []))
        
        return practices[:6]  # Return top 6 practices
    
    def get_learning_resources(self, language: str, concepts: List[str]) -> str:
        """Get learning resources for the language and concepts"""
        html = "<html><body style='font-family: Arial, sans-serif; line-height: 1.6;'>"
        html += "<h2>📖 Learning Resources</h2>"
        
        # General resources
        resources = self.resources_db.get(language, {})
        
        if resources:
            html += "<h3>🌐 Online Resources</h3>"
            
            for level, links in resources.items():
                if level == 'indian_specific':
                    html += "<h4>🇮🇳 Indian-Specific Resources</h4>"
                else:
                    html += f"<h4>{level.title()} Level</h4>"
                
                html += "<ul>"
                for link in links:
                    html += f"<li><a href='{link}' target='_blank'>{link}</a></li>"
                html += "</ul>"
        
        # Concept-specific resources
        if concepts:
            html += "<h3>📚 Concept-Specific Learning</h3>"
            for concept in concepts:
                if concept in self.concepts_db:
                    concept_info = self.concepts_db[concept]
                    html += f"<div style='margin: 10px 0; padding: 10px; background-color: #e7f3ff; border-radius: 5px;'>"
                    html += f"<strong>{concept}</strong><br>"
                    html += f"<em>Focus on: {', '.join(concept_info.related_topics[:3])}</em>"
                    html += "</div>"
        
        # Study tips for Indian engineering students
        html += "<h3>🎯 Study Tips for Engineering Students</h3>"
        html += self._get_study_tips()
        
        html += "</body></html>"
        return html
    
    def _get_study_tips(self) -> str:
        """Get study tips specific to Indian engineering students"""
        tips = """
        <div style='background-color: #fff3cd; padding: 15px; border-radius: 5px; margin: 10px 0;'>
            <h4>📚 Exam Preparation Tips</h4>
            <ul>
                <li><strong>Practice University Questions:</strong> Solve previous year question papers from your university</li>
                <li><strong>Focus on Lab Programs:</strong> Master the programs commonly asked in practical exams</li>
                <li><strong>Understand, Don't Memorize:</strong> Focus on understanding concepts rather than rote learning</li>
                <li><strong>Code Daily:</strong> Practice coding every day, even if it's just small programs</li>
            </ul>
        </div>
        
        <div style='background-color: #d1ecf1; padding: 15px; border-radius: 5px; margin: 10px 0;'>
            <h4>💻 Career Development</h4>
            <ul>
                <li><strong>Build Projects:</strong> Create small projects to showcase your skills</li>
                <li><strong>Participate in Coding Competitions:</strong> Join platforms like CodeChef, HackerRank</li>
                <li><strong>Contribute to Open Source:</strong> Start with small contributions to open source projects</li>
                <li><strong>Prepare for Interviews:</strong> Practice data structures and algorithms regularly</li>
            </ul>
        </div>
        
        <div style='background-color: #d4edda; padding: 15px; border-radius: 5px; margin: 10px 0;'>
            <h4>🏛️ University Success</h4>
            <ul>
                <li><strong>Attend Labs Regularly:</strong> Practical sessions are crucial for understanding</li>
                <li><strong>Clear Doubts Immediately:</strong> Don't hesitate to ask professors or seniors</li>
                <li><strong>Form Study Groups:</strong> Collaborate with classmates for better learning</li>
                <li><strong>Use University Resources:</strong> Make use of library, computer labs, and faculty hours</li>
            </ul>
        </div>
        """
        return tips

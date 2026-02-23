#!/usr/bin/env python3
"""
Web Version of AI Code Debugger + Explainer
Flask-based web application for online access
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import sys
import os
from pathlib import Path

# Add src directory to Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from core.code_analyzer import CodeAnalyzer
from core.explanation_engine import ExplanationEngine
from utils.config import Config

app = Flask(__name__)

# Initialize components
config = Config()
analyzer = CodeAnalyzer()
explanation_engine = ExplanationEngine()

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_code():
    """Analyze code endpoint"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        language = data.get('language', 'Python')
        
        if not code.strip():
            return jsonify({'error': 'No code provided'}), 400
        
        # Perform analysis
        results = analyzer.analyze_code(code, language)
        
        # Generate explanations
        explanation = explanation_engine.explain_code(code, language, results)
        resources = explanation_engine.get_learning_resources(
            language, 
            results.get('concepts', [])
        )
        
        return jsonify({
            'success': True,
            'results': results,
            'explanation': explanation,
            'resources': resources
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/languages')
def get_languages():
    """Get supported languages"""
    return jsonify({
        'languages': config.get_supported_languages(),
        'file_extensions': {
            lang: config.get_file_extensions(lang) 
            for lang in config.get_supported_languages()
        }
    })

@app.route('/examples/<language>')
def get_examples(language):
    """Get example code for a language"""
    examples = {
        'Python': '''
# Python Example: Factorial and Prime Numbers
def factorial(n):
    """Calculate factorial using recursion"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def is_prime(num):
    """Check if a number is prime"""
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# Test the functions
print(f"Factorial of 5: {factorial(5)}")
print(f"Is 17 prime? {is_prime(17)}")
        ''',
        'C++': '''
// C++ Example: Student Management System
#include <iostream>
#include <vector>
#include <string>
using namespace std;

class Student {
private:
    string name;
    int rollNumber;
    double marks;
    
public:
    Student(string n, int roll, double m) 
        : name(n), rollNumber(roll), marks(m) {}
    
    void display() {
        cout << "Name: " << name << endl;
        cout << "Roll: " << rollNumber << endl;
        cout << "Marks: " << marks << endl;
    }
    
    char getGrade() {
        if (marks >= 90) return 'A';
        if (marks >= 80) return 'B';
        if (marks >= 70) return 'C';
        if (marks >= 60) return 'D';
        return 'F';
    }
};

int main() {
    Student s1("Rahul", 101, 85.5);
    s1.display();
    cout << "Grade: " << s1.getGrade() << endl;
    return 0;
}
        ''',
        'Java': '''
// Java Example: Bank Account
public class BankAccount {
    private String accountNumber;
    private double balance;
    
    public BankAccount(String accountNumber, double initialBalance) {
        this.accountNumber = accountNumber;
        this.balance = initialBalance;
    }
    
    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
            System.out.println("Deposited: " + amount);
        }
    }
    
    public void withdraw(double amount) {
        if (amount > 0 && amount <= balance) {
            balance -= amount;
            System.out.println("Withdrawn: " + amount);
        } else {
            System.out.println("Insufficient funds");
        }
    }
    
    public double getBalance() {
        return balance;
    }
    
    public static void main(String[] args) {
        BankAccount account = new BankAccount("12345", 1000.0);
        account.deposit(500.0);
        account.withdraw(200.0);
        System.out.println("Final Balance: " + account.getBalance());
    }
}
        ''',
        'JavaScript': '''
// JavaScript Example: Array Operations
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

// Array methods demonstration
const doubled = numbers.map(num => num * 2);
const evens = numbers.filter(num => num % 2 === 0);
const sum = numbers.reduce((acc, num) => acc + num, 0);

// Object-oriented example
class Calculator {
    constructor() {
        this.history = [];
    }
    
    add(a, b) {
        const result = a + b;
        this.history.push(`${a} + ${b} = ${result}`);
        return result;
    }
    
    multiply(a, b) {
        const result = a * b;
        this.history.push(`${a} * ${b} = ${result}`);
        return result;
    }
    
    getHistory() {
        return this.history;
    }
}

// Test the calculator
const calc = new Calculator();
console.log("Add:", calc.add(5, 3));
console.log("Multiply:", calc.multiply(4, 6));
console.log("History:", calc.getHistory());
        ''',
        'C': '''
// C Example: Linked List
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

// Function to create a new node
struct Node* createNode(int data) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    if (newNode == NULL) {
        printf("Memory allocation failed\\n");
        return NULL;
    }
    newNode->data = data;
    newNode->next = NULL;
    return newNode;
}

// Function to insert at the beginning
void insertAtBeginning(struct Node** head, int data) {
    struct Node* newNode = createNode(data);
    if (*head == NULL) {
        *head = newNode;
    } else {
        newNode->next = *head;
        *head = newNode;
    }
}

// Function to print the list
void printList(struct Node* head) {
    struct Node* current = head;
    while (current != NULL) {
        printf("%d -> ", current->data);
        current = current->next;
    }
    printf("NULL\\n");
}

int main() {
    struct Node* head = NULL;
    
    insertAtBeginning(&head, 30);
    insertAtBeginning(&head, 20);
    insertAtBeginning(&head, 10);
    
    printf("Linked List: ");
    printList(head);
    
    return 0;
}
        '''
    }
    
    if language in examples:
        return jsonify({'example': examples[language]})
    else:
        return jsonify({'error': 'Language not supported'}), 404

@app.route('/static/<path:filename>')
def static_files(filename):
    """Serve static files"""
    return send_from_directory('static', filename)

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    templates_dir = Path(__file__).parent / 'templates'
    templates_dir.mkdir(exist_ok=True)
    
    # Create static directory if it doesn't exist
    static_dir = Path(__file__).parent / 'static'
    static_dir.mkdir(exist_ok=True)
    
    print("Starting AI Code Debugger Web Server...")
    print("Open http://localhost:5000 in your browser")
    print("Made for Engineering Students in India")
    
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)

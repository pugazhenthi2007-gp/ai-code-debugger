// Sample C++ Program for Testing
// This program demonstrates various programming concepts

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using namespace std;

// Function to calculate factorial
int calculateFactorial(int n) {
    if (n <= 1) {
        return 1;
    }
    return n * calculateFactorial(n - 1);
}

// Function to find prime numbers
vector<int> findPrimeNumbers(int limit) {
    vector<int> primes;
    
    for (int num = 2; num <= limit; ++num) {
        bool isPrime = true;
        for (int i = 2; i * i <= num; ++i) {
            if (num % i == 0) {
                isPrime = false;
                break;
            }
        }
        if (isPrime) {
            primes.push_back(num);
        }
    }
    
    return primes;
}

// Student class to demonstrate OOP concepts
class Student {
private:
    string name;
    string rollNumber;
    vector<int> marks;

public:
    // Constructor
    Student(string n, string roll, vector<int> m) 
        : name(n), rollNumber(roll), marks(m) {}
    
    // Calculate grade based on marks
    char calculateGrade() {
        int sum = 0;
        for (int mark : marks) {
            sum += mark;
        }
        double average = static_cast<double>(sum) / marks.size();
        
        if (average >= 90) return 'A';
        else if (average >= 80) return 'B';
        else if (average >= 70) return 'C';
        else if (average >= 60) return 'D';
        else return 'F';
    }
    
    // Display student information
    void displayInfo() {
        char grade = calculateGrade();
        cout << "Name: " << name << endl;
        cout << "Roll Number: " << rollNumber << endl;
        cout << "Grade: " << grade << endl;
    }
    
    // Getter methods
    string getName() const { return name; }
    string getRollNumber() const { return rollNumber; }
};

// Function to demonstrate vector operations
void demonstrateVector() {
    vector<int> numbers = {5, 2, 8, 1, 9, 3};
    
    cout << "Original vector: ";
    for (int num : numbers) {
        cout << num << " ";
    }
    cout << endl;
    
    // Sort the vector
    sort(numbers.begin(), numbers.end());
    
    cout << "Sorted vector: ";
    for (int num : numbers) {
        cout << num << " ";
    }
    cout << endl;
    
    // Find an element
    auto it = find(numbers.begin(), numbers.end(), 8);
    if (it != numbers.end()) {
        cout << "Found 8 at position: " << distance(numbers.begin(), it) << endl;
    }
}

// Main function
int main() {
    cout << "=== C++ Program Demonstration ===" << endl;
    
    // Test factorial function
    int number = 5;
    int result = calculateFactorial(number);
    cout << "Factorial of " << number << " is " << result << endl;
    
    // Test prime numbers
    vector<int> primes = findPrimeNumbers(20);
    cout << "Prime numbers up to 20: ";
    for (int prime : primes) {
        cout << prime << " ";
    }
    cout << endl;
    
    // Test Student class
    vector<int> marks = {85, 90, 78, 92, 88};
    Student student1("Rahul Kumar", "CS101", marks);
    student1.displayInfo();
    
    // Demonstrate vector operations
    demonstrateVector();
    
    // Pointer demonstration
    int x = 10;
    int* ptr = &x;
    cout << "Value of x: " << x << endl;
    cout << "Address of x: " << &x << endl;
    cout << "Value pointed by ptr: " << *ptr << endl;
    
    // Exception handling
    try {
        int divisor = 0;
        if (divisor == 0) {
            throw runtime_error("Division by zero");
        }
        int result = 10 / divisor;
        cout << "Result: " << result << endl;
    } catch (const exception& e) {
        cout << "Exception caught: " << e.what() << endl;
    }
    
    cout << "Program completed successfully!" << endl;
    return 0;
}

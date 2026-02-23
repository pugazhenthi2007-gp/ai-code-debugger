# Sample Python Program for Testing
# This program demonstrates various programming concepts

def calculate_factorial(n):
    """Calculate factorial of a number using recursion"""
    if n <= 1:
        return 1
    return n * calculate_factorial(n - 1)

def find_prime_numbers(limit):
    """Find prime numbers up to a given limit"""
    primes = []
    for num in range(2, limit + 1):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes

class Student:
    """Student class to demonstrate OOP concepts"""
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks
    
    def calculate_grade(self):
        """Calculate grade based on marks"""
        average = sum(self.marks) / len(self.marks)
        if average >= 90:
            return 'A'
        elif average >= 80:
            return 'B'
        elif average >= 70:
            return 'C'
        elif average >= 60:
            return 'D'
        else:
            return 'F'
    
    def display_info(self):
        """Display student information"""
        grade = self.calculate_grade()
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Grade: {grade}")

# Main program
if __name__ == "__main__":
    # Test factorial function
    number = 5
    result = calculate_factorial(number)
    print(f"Factorial of {number} is {result}")
    
    # Test prime numbers
    primes = find_prime_numbers(20)
    print(f"Prime numbers up to 20: {primes}")
    
    # Test Student class
    student1 = Student("Rahul Kumar", "CS101", [85, 90, 78, 92, 88])
    student1.display_info()
    
    # List comprehension example
    squares = [x**2 for x in range(1, 11)]
    print(f"Squares: {squares}")
    
    # Exception handling example
    try:
        result = 10 / 0
    except ZeroDivisionError:
        print("Cannot divide by zero!")
    finally:
        print("Exception handling demo completed")

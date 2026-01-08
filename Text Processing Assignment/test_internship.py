#!/usr/bin/env python3
"""
Test Cases for Text Processing Internship Assignment
Run this file to verify your solution
"""


def test_analyze_text():
    """Test cases for analyze_text function"""
    print("Testing analyze_text function...")

    test_cases = [
        # Basic tests
        ("Hello world! How are you today?",
         {'word_count': 6, 'sentence_count': 2, 'vowel_count': 10, 'digit_count': 0}),
        ("", {'word_count': 0, 'sentence_count': 0, 'vowel_count': 0, 'digit_count': 0}),
        ("I have 5 apples and 3 oranges.", {'word_count': 7, 'sentence_count': 1, 'vowel_count': 9, 'digit_count': 2}),
        ("What?! Amazing!", {'word_count': 2, 'sentence_count': 3, 'vowel_count': 4, 'digit_count': 0}),
        ("A", {'word_count': 1, 'sentence_count': 0, 'vowel_count': 1, 'digit_count': 0}),

        # Edge cases
        ("123 456 789", {'word_count': 3, 'sentence_count': 0, 'vowel_count': 0, 'digit_count': 9}),
        ("   spaced   out   words   ", {'word_count': 3, 'sentence_count': 0, 'vowel_count': 5, 'digit_count': 0}),
        ("UPPERCASE lowercase MiXeD", {'word_count': 3, 'sentence_count': 0, 'vowel_count': 10, 'digit_count': 0}),
        ("No vowels? Try: bcdfg!", {'word_count': 4, 'sentence_count': 2, 'vowel_count': 3, 'digit_count': 0}),
        ("Multiple...periods...here.", {'word_count': 1, 'sentence_count': 7, 'vowel_count': 8, 'digit_count': 0}),
    ]

    return test_cases


def test_classify_feedback():
    """Test cases for classify_feedback function"""
    print("Testing classify_feedback function...")

    test_cases = [
        # Basic positive
        ("This is good work", "POSITIVE"),
        ("Great job! Amazing results", "POSITIVE"),
        ("I love this excellent service", "POSITIVE"),

        # Basic negative
        ("This is bad work", "NEGATIVE"),
        ("Terrible service, awful experience", "NEGATIVE"),
        ("I hate this horrible product", "NEGATIVE"),

        # Neutral cases
        ("This is work", "NEUTRAL"),
        ("Good and bad mixed", "NEUTRAL"),
        ("", "NEUTRAL"),
        ("No sentiment words here", "NEUTRAL"),

        # Edge cases
        ("GOOD EXCELLENT", "POSITIVE"),  # Case insensitive
        ("good bad good", "POSITIVE"),  # More positive than negative
        ("bad terrible bad good", "NEGATIVE"),  # More negative than positive
        ("wonderful terrible", "NEUTRAL"),  # Equal count
    ]

    return test_cases


def test_validate_employee_data():
    """Test cases for validate_employee_data function"""
    print("Testing validate_employee_data function...")

    test_cases = [
        # Valid cases
        ("123456:John Doe:IT:75000.50", True),
        ("789012:Jane Smith:HR:65000", True),
        ("111111:Bob Johnson:FINANCE:90000.00", True),
        ("222222:Alice Brown:MARKETING:55000", True),
        ("333333:Charlie Wilson:OPERATIONS:80000.25", True),

        # Invalid ID cases
        ("12345:John Doe:IT:75000", False),  # Too short
        ("1234567:John Doe:IT:75000", False),  # Too long
        ("12345A:John Doe:IT:75000", False),  # Contains letter

        # Invalid name cases
        ("123456:John123:IT:75000", False),  # Contains digit
        ("123456:John@Doe:IT:75000", False),  # Contains symbol
        ("123456::IT:75000", False),  # Empty name

        # Invalid department cases
        ("123456:John Doe:Engineering:75000", False),  # Invalid dept
        ("123456:John Doe:it:75000", False),  # Wrong case
        ("123456:John Doe::75000", False),  # Empty dept

        # Invalid salary cases
        ("123456:John Doe:IT:75000.50.25", False),  # Multiple decimals
        ("123456:John Doe:IT:75000A", False),  # Contains letter
        ("123456:John Doe:IT:", False),  # Empty salary
        ("123456:John Doe:IT:-5000", False),  # Negative (contains -)

        # Format issues
        ("123456:John Doe:IT", False),  # Missing field
        ("123456:John Doe:IT:75000:", False),  # Extra colon
        ("", False),  # Empty string
    ]

    return test_cases


def test_generate_summary_report():
    """Test cases for generate_summary_report function"""
    print("Testing generate_summary_report function...")

    test_cases = [
        # Basic case
        ([
             "123456:John Doe:IT:75000",
             "789012:Jane Smith:HR:65000"
         ],
         "Total Employees: 2\nAverage Salary: 70000.00\nLargest Department: HR, IT (tie)\nHighest Paid Department: IT"),

        # Single employee
        ([
             "123456:John Doe:IT:75000"
         ], "Total Employees: 1\nAverage Salary: 75000.00\nLargest Department: IT\nHighest Paid Department: IT"),

        # Multiple departments
        ([
             "123456:John Doe:IT:80000",
             "789012:Jane Smith:IT:70000",
             "111111:Bob Johnson:HR:60000",
             "222222:Alice Brown:FINANCE:90000"
         ], "Total Employees: 4\nAverage Salary: 75000.00\nLargest Department: IT\nHighest Paid Department: FINANCE"),

        # Tie in department size
        ([
             "123456:John Doe:IT:80000",
             "789012:Jane Smith:HR:60000",
             "111111:Bob Johnson:FINANCE:70000"
         ],
         "Total Employees: 3\nAverage Salary: 70000.00\nLargest Department: FINANCE, HR, IT (tie)\nHighest Paid Department: IT"),

        # Empty list
        ([], "Total Employees: 0\nAverage Salary: 0.00\nLargest Department: None\nHighest Paid Department: None"),
    ]

    return test_cases


def run_tests(solution_module):
    """Run all test cases against the solution"""
    total_tests = 0
    passed_tests = 0

    # Test analyze_text
    print("=" * 50)
    for i, (input_text, expected) in enumerate(test_analyze_text()):
        total_tests += 1
        try:
            result = solution_module.analyze_text(input_text)
            if result == expected:
                print(f"✓ Test {i + 1} passed")
                passed_tests += 1
            else:
                print(f"✗ Test {i + 1} failed: Expected {expected}, got {result}")
        except Exception as e:
            print(f"✗ Test {i + 1} error: {e}")

    # Test classify_feedback
    print("=" * 50)
    for i, (input_text, expected) in enumerate(test_classify_feedback()):
        total_tests += 1
        try:
            result = solution_module.classify_feedback(input_text)
            if result == expected:
                print(f"✓ Test {i + 1} passed")
                passed_tests += 1
            else:
                print(f"✗ Test {i + 1} failed: Expected {expected}, got {result}")
        except Exception as e:
            print(f"✗ Test {i + 1} error: {e}")

    # Test validate_employee_data
    print("=" * 50)
    for i, (input_data, expected) in enumerate(test_validate_employee_data()):
        total_tests += 1
        try:
            result = solution_module.validate_employee_data(input_data)
            if result == expected:
                print(f"✓ Test {i + 1} passed")
                passed_tests += 1
            else:
                print(f"✗ Test {i + 1} failed: Expected {expected}, got {result}")
        except Exception as e:
            print(f"✗ Test {i + 1} error: {e}")

    # Test generate_summary_report
    print("=" * 50)
    for i, (input_data, expected) in enumerate(test_generate_summary_report()):
        total_tests += 1
        try:
            result = solution_module.generate_summary_report(input_data)
            if result == expected:
                print(f"✓ Test {i + 1} passed")
                passed_tests += 1
            else:
                print(f"✗ Test {i + 1} failed:")
                print(f"Expected:\n{expected}")
                print(f"Got:\n{result}")
        except Exception as e:
            print(f"✗ Test {i + 1} error: {e}")

    print("=" * 50)
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Score: {(passed_tests / total_tests) * 100:.1f}%")


if __name__ == "__main__":
    # Import the solution file
    try:
        import internship_solution as solution

        run_tests(solution)
    except ImportError:
        print("Error: Could not import internship_solution.py")
        print("Make sure your solution file is named 'internship_solution.py'")
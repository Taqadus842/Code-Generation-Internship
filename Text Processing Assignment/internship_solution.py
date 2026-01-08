"""
Template for Text Processing Internship Assignment
Filled Solution
Uses only: if, while, for, variables, functions, and string slicing
"""


def analyze_text(text):
    """
    Analyze text and return statistics
    Returns dict with word_count, sentence_count, vowel_count, digit_count
    """
    result = {
        'word_count': 0,
        'sentence_count': 0,
        'vowel_count': 0,
        'digit_count': 0
    }

    if len(text) == 0:
        return result

    # Count words (separated by spaces)
    in_word = False
    for ch in text:
        if ch != ' ' and in_word is False:
            result['word_count'] += 1
            in_word = True
        if ch == ' ':
            in_word = False

    # Count sentences (ending with . ! ?)
    for ch in text:
        if ch == '.' or ch == '!' or ch == '?':
            result['sentence_count'] += 1

    # Count vowels (a, e, i, o, u - case insensitive)
    vowels = "aeiou"
    for ch in text:
        if 'A' <= ch <= 'Z':
            ch = chr(ord(ch) + 32)
        if ch in vowels:
            result['vowel_count'] += 1

    # Count digits (0-9)
    for ch in text:
        if '0' <= ch <= '9':
            result['digit_count'] += 1

    return result


def classify_feedback(feedback_text):
    """
    Classify feedback as POSITIVE, NEGATIVE, or NEUTRAL
    """
    positive_words = ["good", "great", "excellent", "amazing", "love", "best", "wonderful", "fantastic"]
    negative_words = ["bad", "terrible", "awful", "hate", "worst", "horrible", "disappointing", "poor"]

    # Convert to lowercase manually
    lower_text = ""
    for ch in feedback_text:
        if 'A' <= ch <= 'Z':
            lower_text += chr(ord(ch) + 32)
        else:
            lower_text += ch

    # Split text into words manually
    words = []
    current_word = ""
    for ch in lower_text:
        if ch != ' ':
            current_word += ch
        else:
            if len(current_word) > 0:
                words.append(current_word)
                current_word = ""
    if len(current_word) > 0:
        words.append(current_word)

    positive_count = 0
    negative_count = 0

    # Count positive and negative words
    for word in words:
        for p in positive_words:
            if word == p:
                positive_count += 1
        for n in negative_words:
            if word == n:
                negative_count += 1

    # Return classification based on counts
    if positive_count > negative_count:
        return "POSITIVE"
    elif negative_count > positive_count:
        return "NEGATIVE"
    else:
        return "NEUTRAL"


def validate_employee_data(data_string):
    """
    Validate employee data string format: ID:NAME:DEPARTMENT:SALARY
    """
    if len(data_string) == 0:
        return False

    # Split by colons manually
    parts = []
    current_part = ""
    for ch in data_string:
        if ch != ':':
            current_part += ch
        else:
            parts.append(current_part)
            current_part = ""
    parts.append(current_part)

    # Must have exactly 4 parts
    if len(parts) != 4:
        return False

    emp_id, name, department, salary = parts[0], parts[1], parts[2], parts[3]

    # Validate ID: exactly 6 digits
    if len(emp_id) != 6:
        return False
    for ch in emp_id:
        if ch < '0' or ch > '9':
            return False

    # Validate NAME: only letters and spaces
    for ch in name:
        if not (ch == ' ' or ('A' <= ch <= 'Z') or ('a' <= ch <= 'z')):
            return False

    # Validate DEPARTMENT
    valid_departments = ["HR", "IT", "FINANCE", "MARKETING", "OPERATIONS"]
    is_valid = False
    for d in valid_departments:
        if department == d:
            is_valid = True
    if not is_valid:
        return False

    # Validate SALARY: digits and at most one decimal point
    dot_count = 0
    for ch in salary:
        if ch == '.':
            dot_count += 1
        elif ch < '0' or ch > '9':
            return False
    if dot_count > 1:
        return False

    return True


def generate_summary_report(employee_records):
    """
    Generate summary report from valid employee records
    """
    if len(employee_records) == 0:
        return "Total Employees: 0\nAverage Salary: 0.00\nLargest Department: None\nHighest Paid Department: None"

    employees = []

    for record in employee_records:
        parts = []
        current_part = ""
        for ch in record:
            if ch != ':':
                current_part += ch
            else:
                parts.append(current_part)
                current_part = ""
        parts.append(current_part)

        emp_id, name, department, salary_str = parts[0], parts[1], parts[2], parts[3]

        # Convert salary string to float manually
        salary = 0.0
        decimal = False
        divisor = 1.0
        for ch in salary_str:
            if ch == '.':
                decimal = True
            else:
                digit = ord(ch) - ord('0')
                if not decimal:
                    salary = salary * 10 + digit
                else:
                    divisor *= 10
                    salary += digit / divisor

        employees.append({
            'id': emp_id,
            'name': name,
            'department': department,
            'salary': salary
        })

    total_employees = len(employees)
    total_salary = 0.0
    for emp in employees:
        total_salary += emp['salary']

    avg_salary = total_salary / total_employees

    dept_counts = {}
    dept_totals = {}

    for emp in employees:
        dept = emp['department']
        if dept not in dept_counts:
            dept_counts[dept] = 1
            dept_totals[dept] = emp['salary']
        else:
            dept_counts[dept] += 1
            dept_totals[dept] += emp['salary']

    max_count = 0
    for d in dept_counts:
        if dept_counts[d] > max_count:
            max_count = dept_counts[d]

    largest_depts = []
    for d in dept_counts:
        if dept_counts[d] == max_count:
            largest_depts.append(d)

    # Alphabetical sort (manual)
    for i in range(len(largest_depts)):
        for j in range(i + 1, len(largest_depts)):
            if largest_depts[i] > largest_depts[j]:
                largest_depts[i], largest_depts[j] = largest_depts[j], largest_depts[i]

    if len(largest_depts) == 1:
        largest_dept_str = largest_depts[0]
    else:
        largest_dept_str = ""
        for i in range(len(largest_depts)):
            largest_dept_str += largest_depts[i]
            if i != len(largest_depts) - 1:
                largest_dept_str += ", "
        largest_dept_str += " (tie)"

    highest_avg = 0.0
    highest_dept = ""

    for d in dept_totals:
        avg = dept_totals[d] / dept_counts[d]
        if avg > highest_avg:
            highest_avg = avg
            highest_dept = d

    avg_salary_str = str(int(avg_salary))
    decimal_part = int((avg_salary - int(avg_salary)) * 100)
    if decimal_part < 10:
        avg_salary_str += ".0" + str(decimal_part)
    else:
        avg_salary_str += "." + str(decimal_part)

    return f"Total Employees: {total_employees}\nAverage Salary: {avg_salary_str}\nLargest Department: {largest_dept_str}\nHighest Paid Department: {highest_dept}"


def main():
    print("=== Text Processing System Demo ===\n")

    sample_text = "Hello world! How are you today? I have 5 cats."
    print(analyze_text(sample_text))

    feedback = "The service was excellent and amazing!"
    print(classify_feedback(feedback))

    print(validate_employee_data("123456:John Doe:IT:75000.50"))
    print(validate_employee_data("12345:John123:INVALID:75000.50.25"))

    sample_records = [
        "123456:John Doe:IT:80000",
        "789012:Jane Smith:IT:70000",
        "111111:Bob Johnson:HR:60000",
        "222222:Alice Brown:FINANCE:90000"
    ]
    print(generate_summary_report(sample_records))


if __name__ == "__main__":
    main()

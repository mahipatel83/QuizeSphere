# ================= ADVANCED PYTHON MCQs =================

PYTHON_ADVANCED = {
    1: {
        "question": "What will be the output of the following code?\nprint(True + False * True)",
        "options": ["0", "1", "2", "Error"],
        "answer": 2   # option index (1–4)
    },
    2: {
        "question": "What is the output?\nprint(3 ** 2 ** 1)",
        "options": ["9", "6", "3", "81"],
        "answer": 1
    },
    3: {
        "question": "What will be printed?\na = 0\nb = 6\nprint(a or b and a)",
        "options": ["0", "6", "True", "False"],
        "answer": 1
    },
    4: {
        "question": "What is the output?\nprint(int('5') == 5)",
        "options": ["True", "False", "Error", "None"],
        "answer": 1
    },
    5: {
        "question": "What will be the output?\nx = 10\ndef func():\n    x = 5\nfunc()\nprint(x)",
        "options": ["5", "10", "Error", "None"],
        "answer": 2
    },
    6: {
        "question": "What is the output?\nprint(True ** False)",
        "options": ["1", "0", "Error", "False"],
        "answer": 1
    },
    7: {
        "question": "What will be printed?\nprint(bool([]))",
        "options": ["True", "False", "Error", "None"],
        "answer": 2
    },
    8: {
        "question": "What is the output?\nprint(5/2 == 2)",
        "options": ["True", "False", "Error", "None"],
        "answer": 2
    },
    9: {
        "question": "What is the output?\nprint(type(lambda x: x))",
        "options": ["function", "class", "<class 'function'>", "<class 'lambda'>"],
        "answer": 3
    },
    10: {
        "question": "What is the output?\ndef f():\n    return\nprint(f())",
        "options": ["0", "None", "Error", "False"],
        "answer": 2
    },
    11: {
        "question": "What is the output?\nprint(2 * 3 ** 2)",
        "options": ["36", "18", "12", "6"],
        "answer": 2
    },
    12: {
        "question": "What will be printed?\nprint('Hello'.find('e'))",
        "options": ["0", "1", "-1", "Error"],
        "answer": 2
    },
    13: {
        "question": "What is the output?\na = 5\nb = 10\na, b = b, a\nprint(a, b)",
        "options": ["5 10", "10 5", "Error", "None"],
        "answer": 2
    },
    14: {
        "question": "What is the output?\nprint(bool(None))",
        "options": ["True", "False", "Error", "None"],
        "answer": 2
    },
    15: {
        "question": "What will be the output?\nprint(True + True * False)",
        "options": ["0", "1", "2", "Error"],
        "answer": 2
    },
    16: {
        "question": "What is the output?\nprint('5' + '5')",
        "options": ["10", "55", "Error", "None"],
        "answer": 2
    },
    17: {
        "question": "What is the output?\nx = 0\nwhile True:\n    x += 1\n    if x == 3:\n        break\nprint(x)",
        "options": ["2", "3", "4", "Infinite loop"],
        "answer": 2
    },
    18: {
        "question": "What is the output?\nprint(10 > 5 or 3 > 10)",
        "options": ["True", "False", "Error", "None"],
        "answer": 1
    },
    19: {
        "question": "What is the output?\nprint(type((10)))",
        "options": ["tuple", "int", "list", "Error"],
        "answer": 2
    },
    20: {
        "question": "What is the output?\nprint(not False and False)",
        "options": ["True", "False", "Error", "None"],
        "answer": 2
    }
}
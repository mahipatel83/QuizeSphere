import random

# All 20 questions
QUESTIONS = {
    1: {
        "question": "What is the output?\nprint(False + True * True)",
        "options": ["0", "1", "2", "Error"],
        "answer": 2
    },
    2: {
        "question": "What is the output?\nprint(4 ** 2 ** 1)",
        "options": ["16", "8", "4", "64"],
        "answer": 1
    },
    3: {
        "question": "What will be printed?\nprint(bool(\"\"))",
        "options": ["True", "False", "Error", "None"],
        "answer": 2
    },
    4: {
        "question": "What is the output?\nprint(type({}))",
        "options": ["<class 'set'>", "<class 'list'>", "<class 'dict'>", "<class 'tuple'>"],
        "answer": 3
    },
    5: {
        "question": "What is the output?\nprint(7 // 3)",
        "options": ["2", "2.3", "3", "Error"],
        "answer": 1
    },
    6: {
        "question": "What will be printed?\nprint(\"Python\"[1:4])",
        "options": ["Pyt", "yth", "tho", "yth"],
        "answer": 4
    },
    7: {
        "question": "What is the output?\nprint(5 == \"5\")",
        "options": ["True", "False", "Error", "None"],
        "answer": 2
    },
    8: {
        "question": "What will be printed?\nx = 3\nx += 2\nprint(x)",
        "options": ["3", "5", "6", "Error"],
        "answer": 2
    },
    9: {
        "question": "What is the output?\nprint(bool([0]))",
        "options": ["True", "False", "Error", "None"],
        "answer": 1
    },
    10: {
        "question": "Which of the following is mutable?",
        "options": ["Tuple", "String", "List", "int"],
        "answer": 3
    },
    11: {
        "question": "What is the output?\nprint(\"abc\" * 3)",
        "options": ["abc3", "abcabcabc", "Error", "abc abc abc"],
        "answer": 2
    },
    12: {
        "question": "What is the output?\nprint(type(None))",
        "options": ["None", "null", "<class 'NoneType'>", "Error"],
        "answer": 3
    },
    13: {
        "question": "What will be printed?\nfor i in range(1,4): print(i,end=\"\")",
        "options": ["123", "012", "1234", "Error"],
        "answer": 1
    },
    14: {
        "question": "What is the output?\nprint(not (True and False))",
        "options": ["True", "False", "Error", "None"],
        "answer": 1
    },
    15: {
        "question": "What is the output?\nprint(len([]))",
        "options": ["0", "1", "Error", "None"],
        "answer": 1
    },
    16: {
        "question": "What will be printed?\nprint(10 > 5 and 5 > 20)",
        "options": ["True", "False", "Error", "None"],
        "answer": 2
    },
    17: {
        "question": "What is the output?\nprint(type((5,)))",
        "options": ["<class 'int'>", "<class 'tuple'>", "<class 'list'>", "Error"],
        "answer": 2
    },
    18: {
        "question": "Which operator is used for logical AND?",
        "options": ["&", "&&", "and", "AND"],
        "answer": 3
    },
    19: {
        "question": "What is the output?\nprint(bool(None))",
        "options": ["True", "False", "Error", "None"],
        "answer": 2
    },
    20: {
        "question": "What is the output?\nprint(\"HELLO\".lower())",
        "options": ["hello", "HELLO", "Hello", "Error"],
        "answer": 1
    }
}

def get_random_questions(n=5):
    ids = list(QUESTIONS.keys())
    return random.sample(ids, n)
import random

# All 20 FSD questions
QUESTIONS_FSD = {
    1: {"question": "Which HTML tag is used to define navigation links?", "options": ["<nav>", "<menu>", "<header>", "<section>"], "answer": 1},
    2: {"question": "Which CSS unit is relative to the root element font size?", "options": ["px", "em", "rem", "%"], "answer": 3},
    3: {"question": "Which HTML attribute is required for accessibility in images?", "options": ["src", "alt", "title", "width"], "answer": 2},
    4: {"question": "Which CSS property aligns text horizontally?", "options": ["vertical-align", "align-text", "text-align", "justify-content"], "answer": 3},
    5: {"question": "Which JavaScript method converts string to integer?", "options": ["Number()", "parseInt()", "toInt()", "convert()"], "answer": 2},
    6: {"question": "Which Bootstrap class hides element on all screen sizes?", "options": [".d-hidden", ".hide", ".d-none", ".invisible"], "answer": 3},
    7: {"question": "Which HTML input type allows file upload?", "options": ["text", "image", "upload", "file"], "answer": 4},
    8: {"question": "Which CSS property controls element transparency?", "options": ["filter", "visibility", "opacity", "display"], "answer": 3},
    9: {"question": "Which JavaScript operator checks value and type equality?", "options": ["==", "!=", "===", "<="], "answer": 3},
    10: {"question": "Which Bootstrap class creates a button?", "options": [".btn", ".button", ".btn-group", ".btn-box"], "answer": 1},
    11: {"question": "Which HTML tag is used for ordered list?", "options": ["<ul>", "<ol>", "<li>", "<list>"], "answer": 2},
    12: {"question": "Which CSS layout is one-dimensional?", "options": ["Grid", "Table", "Flexbox", "Float"], "answer": 3},
    13: {"question": "Which JavaScript event fires when page loads?", "options": ["onload", "onclick", "onchange", "onsubmit"], "answer": 1},
    14: {"question": "Which Bootstrap class adds spacing (margin/padding)?", "options": [".space-*", ".gap-*", ".m-* / .p-*", ".layout-*"], "answer": 3},
    15: {"question": "Which HTML tag is used for footer section?", "options": ["<bottom>", "<footer>", "<end>", "<section>"], "answer": 2},
    16: {"question": "Which CSS property hides overflow content?", "options": ["display", "hidden", "overflow", "visibility"], "answer": 3},
    17: {"question": "Which JavaScript method adds element at end of array?", "options": ["push()", "pop()", "shift()", "unshift()"], "answer": 1},
    18: {"question": "Which Bootstrap class makes image responsive?", "options": [".img-auto", ".img-fluid", ".img-responsive", ".image-flex"], "answer": 2},
    19: {"question": "Which HTML tag is used to add audio?", "options": ["<sound>", "<music>", "<audio>", "<media>"], "answer": 3},
    20: {"question": "Which CSS property sets font style?", "options": ["font-weight", "font-style", "text-style", "font-family"], "answer": 2}
}

# Function to get 5 random question IDs
def get_random_questions_fsd(n=5):
    ids = list(QUESTIONS_FSD.keys())  # list of all keys (1 to 20)
    return random.sample(ids, n)
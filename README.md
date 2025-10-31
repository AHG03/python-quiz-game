-----

# ❓ Terminal Quiz Game 🧠

A customizable command-line quiz application built in Python. Test your knowledge with multiple-choice questions and receive instant, color-coded feedback\!

-----

## 📝 Overview

This project provides a simple framework for running a quiz directly in your terminal.

### Key Features:

  * **Customizable Content:** Easily change the questions, options, and correct answers within the `main` function.
  * **Randomized Order:** Questions are **shuffled** on every run for variety.
  * **Color-Coded Feedback:** Uses the **`termcolor`** library to display "Correct\!" in green and "Wrong\!" in red.
  * **Final Score:** Displays your final score at the end of the quiz.

-----

## 🚀 Getting Started

### Prerequisites

You need **Python 3** installed, and you must install the **`termcolor`** library, which provides the colored output.

### Installation

1.  **Clone the repository** (or simply download the file):

    ```bash
    git clone https://github.com/AHG03/Python-Terminal-Quiz.git
    cd Python-Terminal-Quiz
    ```

2.  **Install the required library** (`termcolor`):

    ```bash
    pip install termcolor
    ```

3.  **Run the game** from your terminal:

    ```bash
    python quiz.py
    ```

-----

## 🎮 How to Play

The game will present questions one by one.

1.  Read the question and the multiple-choice options (A, B, C, D).
2.  Enter the corresponding letter (**A**, **B**, **C**, or **D**) as your answer. The input is **case-insensitive**.
3.  The game will immediately tell you if your answer was correct or wrong.

### Example Gameplay

```
Question 1: What is the largest ocean on earth?
A. Atlantic
B. Indian
C. Arctic
D. Pacific
Your answer: D
Correct!

Question 2: What is the capital of France?
A. Berlin
B. Madrid
C. Paris
D. Rome
Your answer: B
Wrong! the correct answer is C

Quiz is over! Your final score is 1 out of 3
```

-----

## ⚙️ Customizing the Quiz

You can easily modify the quiz content by editing the `quiz` list in the `main()` function within `quiz.py`.

The structure for each question item must follow this format:

```python
{
    QUESTION: "Your question text here? ",
    OPTIONS: ["A. Option One", "B. Option Two", "C. Correct Option", "D. Option Four"],
    ANSWER: "C" # Must be the letter corresponding to the correct option
}
```

-----

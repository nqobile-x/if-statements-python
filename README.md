# If Statements in Python 🗳️

A beginner-friendly Python script demonstrating the use of conditional statements (`if`, `elif`, `else`) through a voting eligibility checker.

## Features

- ✅ **Age Validation** - Checks user's age input
- 🗳️ **Voting Eligibility** - Determines if user can vote (18+)
- 🔢 **Edge Case Handling** - Handles ages 100+, negative numbers, and minors
- 📝 **User Input** - Interactive terminal-based input

## How It Works

The program asks for the user's age and responds with:

| Age Range | Response |
|-----------|----------|
| 100+ | "You are too old to vote" |
| 18-99 | "You are eligible to vote" |
| Negative | "Sorry, you are not born yet" |
| 0-17 | "You must be 18+ to sign up" |

## How to Run

```bash
python if_statements.py
```

## Example

```
Please enter your age: 25
You are eligible to vote
```

## Requirements

- Python 3.x

## Concepts Demonstrated

- `if` / `elif` / `else` conditional statements
- `input()` function for user input
- `int()` type casting
- Comparison operators (`>=`, `<`)

## Author

Created by **Nqobile**

---
*A beginner Python project demonstrating conditional logic and control flow.*

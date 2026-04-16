# NumberMachine Script

## Overview

This Python script performs three transformations on a **five-digit number** using a custom `NumberMachine` class:

1. Reverse the number
2. Calculate the sum of its digits
3. Increment each digit by 1 (with wrap-around from 9 → 0)

---

## How It Works

- The user inputs a **5-digit number**
- The script validates the input
- It applies three operations:
  - Reverses the number
  - Sums all digits
  - Increments each digit by 1

- The results are printed to the console

---

## Requirements

- Python 3.x

---

## How to Run

1. Save the script to a file, for example:

   ```
   number_machine.py
   ```

2. Open a terminal or command prompt

3. Navigate to the directory where the file is saved:

   ```
   cd path/to/your/file
   ```

4. Run the script:

   ```
   python3 number_machine.py
   ```

---

## Example Usage

```id="example"
Please enter a 5 digit number: 12345
Reversed: 54321
Sum: 15
Incremented: 23456
```

```id="example2"
Please enter a 5 digit number: 99999
Reversed: 99999
Sum: 45
Incremented: 0
```

---

## Notes

- The input **must be a five-digit number** (between 10000 and 99999)
- If the input is invalid, the program will raise a `ValueError`
- Incrementing digits wraps around:
  - 9 becomes 0

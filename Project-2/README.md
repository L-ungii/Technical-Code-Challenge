# Weighted Moving Average Script

## Overview

This Python script computes a **weighted moving average** over the last **N values**.

---

## How It Works

- A list of weights defines how much importance each value has
- New values are added one at a time
- Only the last `N` values (based on weight length) are considered
- If there are not enough values yet, the result is `None`

---

## Requirements

- Python 3.x

---

## How to Run

1. Save the script to a file, for example:

   ```
   weighted_average.py
   ```

2. Open a terminal or command prompt

3. Navigate to the script directory:

   ```
   cd path/to/your/file
   ```

4. Run the script:

   ```
   python weighted_average.py
   ```

---

## Example Output

```id="example-output"
--- Moving Average Test (weights all 1) ---
x=0.0, moving avg=None
x=0.479425538604203, moving avg=None
x=0.8414709848078965, moving avg=None
x=0.9974949866040544, moving avg=None
x=0.9092974268256817, moving avg=0.6455377877687673
...
```

---

## Notes

- The number of weights determines how many values are used

# Pangram Checker Script

## Overview

This Python script checks whether a given sentence is a **pangram**.

A **pangram** is a sentence that contains every letter of the alphabet at least once (e.g., "The quick brown fox jumps over the lazy dog").

---

## How It Works

- The script takes user input phrase
- It converts the text to lowercase
- It removes spaces
- It checks whether all letters from `a` to `z` are present
- It returns `True` if the sentence is a pangram, otherwise `False`

---

## Requirements

- Python 3.x

---

## How to Run

1. Save the script to a file, for example:

   ```
   pangram_checker.py
   ```

2. Open a terminal or command prompt

3. Navigate to the folder where the file is saved:

   ```
   cd path/to/your/file
   ```

4. Run the script:

   ```
   python3 pangram_checker.py
   ```

---

## Example Usage

```id="example"
Check if the phrase is a panagram
Please enter a text: The quick brown fox jumps over the lazy dog
True
```

```id="example2"
Check if the phrase is a panagram
Please enter a text: Hello world
False
```

---

## Notes

- The script ignores spaces but **does not remove punctuation** (e.g., commas, periods)
- It is case-insensitive

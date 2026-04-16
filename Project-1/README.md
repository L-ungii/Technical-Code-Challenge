# Frequent Words Script

## Overview

This Python script analyzes a block of text and returns the top **n most frequently used words**.

## How It Works

- The user inputs a text string.
- The user specifies how many top frequent words (`n`) to return.
- The script counts word occurrences (case-insensitive).
- It outputs the top `n` most frequent words and their counts.

---

## Requirements

- Python 3.x installed on your system

---

## How to Run

1. Save the script to a file, for example:

   ```
   frequent_words.py
   ```

2. Open a terminal or command prompt.

3. Navigate to the folder where the file is saved:

   ```
   cd path/to/your/file
   ```

4. Run the script:

   ```
   python frequent_words.py
   ```

---

## Example Usage

```
Please enter a text: hello world hello test world hello
Set the number of n frequently used words: 2
Top words:  [('hello', 3), ('world', 2)]
```

---

## Notes

- If you enter an invalid number for `n`, the script defaults to **10**.
- Words are treated as lowercase (e.g., "Hello" and "hello" are the same).
- Punctuation is not removed, so words like "hello," and "hello" are treated as different.

---

## Possible Improvements

- Remove punctuation from words

---

## Author

Lungile Sambo

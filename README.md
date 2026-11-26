# PROJECT 8 – TEXT COMPRESSION USING CHARACTER RUNS

## About the Project
The Text Compression Using Character Runs project is designed to compress text strings using Run-Length Encoding (RLE) by grouping consecutive repeated characters with their run counts. It compares the original and compressed lengths to show whether compression reduces space.

## Technologies Used
- **Python** – Used to develop the run-length encoding program.
- **Strings** – Used to traverse input characters and build the encoded output string.
- **Loops** – Used to count consecutive matching characters across the string.
- **Conditional Statements** – Used to handle empty strings, run breaks, and compression benefit checks.
- **Arithmetic Operators** – Used to calculate the space savings percentage.

## Main Features
- Accepts an input string and checks that it is non-empty.
- Groups consecutive identical characters into `<character><count>` runs.
- Compares original length against encoded length.
- Reports space savings percentage when beneficial or notes when encoding is not shorter.

## Algorithm
1. Start the program.
2. Read the input string from the user.
3. If the string is empty, display a message and stop.
4. Initialize `encoded = ""` and `count = 1`.
5. Loop from index `1` to the end of the string: increment `count` if the character matches the previous one, else append `prev_char + str(count)` and reset `count = 1`.
6. Append the last character and its final run count after the loop.
7. Compare original and encoded string lengths and compute percentage savings if shorter.
8. Display the run-length compression report.
9. Stop the program.

## Sample Output
Enter string to compress: WWWWWWWWWBWWWWWWWWWWWWBBBW

----- RUN-LENGTH COMPRESSION REPORT -----
Original String  : WWWWWWWWWBWWWWWWWWWWWWBBBW
Encoded String   : W9B1W12B3W1
Original Length  : 26
Encoded Length   : 11
Result           : Beneficial (Saved 57.69% space)

## Conclusion
This project demonstrates basic lossless text compression using consecutive character runs. It highlights Python concepts such as string traversal, loops, conditional statements, and arithmetic calculations.

# --- Matrix Script Problem ---
import re

try:
    n, m = map(int, input().split())
except (IOError, ValueError):
    print("Error: Invalid input for rows and columns.")
    exit()

matrix = []
for _ in range(n):
    row_input = input()
    row = list(row_input.ljust(m)[:m]) # Ensure the row has exactly M characters, padding with spaces if needed
    matrix.append(row)

decoded_string = ""
for col in range(m):# Read column by column to decode the script
    for row in range(n):
        decoded_string += matrix[row][col]

cleaned_string = re.sub(r'([a-zA-Z0-9])([^a-zA-Z0-9]+)([a-zA-Z0-9])', r'\1 \3', decoded_string) # remove any  non-alphanumeric characters
final_string = re.sub(r'\s+', ' ', re.sub(r'[^a-zA-Z0-9\s]+', ' ', cleaned_string)).strip() #  remove any leading or trailing spaces 

print(final_string)
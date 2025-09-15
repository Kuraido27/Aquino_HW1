data = ()

rows = int(input("Row: "))
columns = int(input("Column: "))

for row in range(1, rows + 1):
    print(f"Row {row}")
    scores = []
    for col in range(1, columns + 1):
        score = float(input(f"\tEnter Score {col}: "))
        scores.append(score)
    data += (tuple(scores),)

print("\nEntered Scores:")
for row_index, row in enumerate(data, start=1):
    print(f"Row {row_index}: ", end='')
    for score in row:
        print(f"{score} ", end='')
    print()

search = float(input("\nEnter Score to search: "))
found = False
for row_index, row in enumerate(data, start=1):
    for col_index, score in enumerate(row, start=1):
        if score == search:
            print(f"Number:{search} row: {row_index} column: {col_index}: found")
            found = True

if not found:
    print("Score not found.")

data = {}

rows = int(input("Row: "))
columns = int(input("Column: "))

for row in range(1, rows + 1):
    print(f"Row {row}")
    scores = []
    for col in range(1, columns + 1):
        score = float(input(f"\tEnter Score {col}: "))
        scores.append(score)
    data[row] = scores

print("\nEntered Scores:")
for row, scores in data.items():
    print(f"Row {row}: ", end='')
    for score in scores:
        print(f"{score} ", end='')
    print()

search = float(input("\nEnter Score to search: "))
found = False

for row, scores in data.items():
    for col_index, score in enumerate(scores, start=1):
        if score == search:
            print(f"Number:{search} row: {row} column: {col_index}: found")
            found = True

if not found:
    print("Score not found.")
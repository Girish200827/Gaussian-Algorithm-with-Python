# Stp 1 - if any zero row, move it to the bottom of the matrix
# Stp 2 - find the first nonzero entry in the column
# nearest to left and move the row to the top of the matrix
# Stp 3 - create a leading one in the first column
# Stp 4 - clear out the column with leading one

empty_matrix = False
zero_matrix = False

def identify_zero_rows(matrix:list):
    global zero_matrix

    if not empty_matrix:
        zero_rows_count = 0
        zero_row_indx = []
        nonzero_row_indx = []

        for row in range(len(matrix[0])):
            row_entries = []
            for col in range(len(matrix)):
                row_entry = matrix[col][row]
                row_entries.append(row_entry)
            if len([t for t in row_entries if t == 0]) == len(row_entries):
                zero_rows_count += 1
                zero_row_indx.append(row)
            else: nonzero_row_indx.append(row)

        if zero_rows_count == len(matrix[0]):
            print("This is a zero matrix.")
            zero_matrix = True
        elif 0 < zero_rows_count:
            interchanged = 0

            for index in nonzero_row_indx:
                if index == interchanged:
                    interchanged += 1
                else:
                    row_1 = []
                    for col in range(len(matrix)):
                        row_1.append(matrix[col][index])
                    for col in range(len(matrix)):
                        matrix[col][interchanged] = row_1[col]
                        matrix[col][index] = 0
                    interchanged += 1

            print("This is not a zero matrix, but has few zero rows.")

        else: print("This matrix has no zero rows.")

    return matrix

def display_matrix(matrix:list):
    global empty_matrix

    if matrix:
        for row in range(len(matrix[0])):
            for col in range(len(matrix)):
                print(matrix[col][row], end=" ")
            print("\n")
    else:
        print("No entries are in the matrix.")
        empty_matrix = True

def main():
    test_matrix = [[0,0,1],[0,0,0],[0,0,0],[1,0,0]]
    display_matrix(matrix=test_matrix)

    processed_matrix = identify_zero_rows(matrix=test_matrix)
    display_matrix(matrix=processed_matrix)

main()

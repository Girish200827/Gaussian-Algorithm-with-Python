# stp1. all zero-rows, if any, are at the bottom of the matrix.
# stp2. In every non-zero row, the first non-zero element is 1 (leading one), and every other element in that column is 0.
# spt3. the leading one in each successive nonzero row is located to the right in the row below it.


empty_matrix = False
zero_matrix = False

def process_zero_rows(matrix):
    global zero_matrix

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
    else:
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

    return matrix

def create_leading_ones(matrix):
    found = 0
    for n in range(len(matrix[0])):
        leading_indx = 0

        for m, col in enumerate(matrix):
            for index, entry in enumerate(col):
                if entry != 0:
                    leading_indx = index
                    found += 1
                    break
            if found >= 1:
                matrix = interchange(leading_indx, 0, matrix)
                a = 1 / (matrix[m][0])
                matrix = type2(a, 0, matrix)
                for row_below in range((len(matrix[0]) - 1), 0, - 1):
                    a = -1 * matrix[m][row_below]
                    matrix = type3(factor=a, row_indx1=0, row_indx2=row_below, matrix=matrix)
                break

    return matrix

def type3(factor, row_indx1, row_indx2, matrix):
    # factor * row1 + row2 -> row2
    row_1, row_2 = [], []

    for col in range(len(matrix)):
        row_1.append(matrix[col][row_indx1])
        row_2.append(matrix[col][row_indx2])
    for col in range(len(matrix)):
        matrix[col][row_indx2] = factor * row_1[col] + row_2[col]

    return matrix

def type2(factor, row_indx, matrix):
    row = []

    for col in range(len(matrix)):
        row.append((matrix[col][row_indx]) * factor)
    for col in range(len(matrix)):
        matrix[col][row_indx] = row[col]

    return matrix

def interchange(row_indx1, row_indx2, matrix):
    row_1, row_2 = [], []

    for col in range(len(matrix)):
        row_1.append(matrix[col][row_indx1])
        row_2.append(matrix[col][row_indx2])
    for col in range(len(matrix)):
        matrix[col][row_indx1] = row_2[col]
        matrix[col][row_indx2] = row_1[col]

    return matrix

def display_matrix(matrix):
    global empty_matrix

    if matrix:
        for row in range(len(matrix[0])):
            for col in range(len(matrix)):
                print(matrix[col][row], end=" ")
            print("\n")
    else:
        print("No entries are in the matrix.")
        empty_matrix = True

    step_print()

def step_print():
    print(" " * 3, "|")
    print(" " * 3, "|")
    print(" " * 3, "V")

def main(matrix):
    display_matrix(matrix=matrix)

    if not empty_matrix:
        stp1_matrix = process_zero_rows(matrix=matrix)
        display_matrix(matrix=stp1_matrix)
        if not zero_matrix:
            stp2_matrix = create_leading_ones(matrix=stp1_matrix)
            display_matrix(matrix=stp2_matrix)

test_matrix = [[0,2],[2,0]]
test_matrix2 = [[0, 0, 1], [1, 0, 1], [0, 0, 2]]

main(test_matrix)

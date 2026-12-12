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
    prev_found = 0
    leading_indx = 0
    #current_row_indx = 0

    for n in range(len(matrix[0])):
        for m, col in enumerate(matrix):
            for index, entry in enumerate(col):
                # find a non-zero in the column
                if (entry != 0 and m == 0 and n == 0) or (entry != 0 and m == n and index > leading_indx):
                    leading_indx = index
                    found += 1
                    break

            if found > prev_found and m == n and col[leading_indx] != 0:
                a = 1 / col[leading_indx]
                matrix = type2(a, leading_indx, matrix)
                if leading_indx == 0:
                    for element in range((len(col) - 1), 0, -1):
                        a = -1 * matrix[m][element]
                        matrix = type3(a, leading_indx, element, matrix)
                elif leading_indx == (len(col) - 1):
                    for element in range(len(col) - 1):
                        a = -1 * matrix[m][element]
                        matrix = type3(a, leading_indx, element, matrix)
                else:
                    for element in range(len(col)):
                        if element != leading_indx:
                            a = -1 * matrix[m][element]
                            matrix = type3(a, leading_indx, element, matrix)
                matrix = interchange(leading_indx, (found - 1), matrix)
                prev_found += 1
                break

    return matrix

def type3(factor, row_indx1, row_indx2, matrix):
    # factor * row1 + row2 -> row2
    row_1, row_2 = find_row(row_indx1, matrix), find_row(row_indx2, matrix)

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
    row_1, row_2 = find_row(row_indx1, matrix), find_row(row_indx2, matrix)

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

def find_row(row_indx, matrix):
    row = []

    for col in range(len(matrix)):
        row.append(matrix[col][row_indx])

    return row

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

test_matrix = [[0, 2, 4, 2], [1, 3, 5, 4], [2, 6, 10, 8], [1, 1, 1, 2]]

main(test_matrix)

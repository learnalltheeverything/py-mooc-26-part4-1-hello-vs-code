# Part 06-03_matrix
# write your solution here
def read_matrix(filename: str) -> list:
    matrix = []
    with open(filename) as file:
        for line in file:
            matrix.append([
                int(num) for num in line.split(",")
            ])

    return matrix

def matrix_sum():
    matrix = read_matrix("matrix.txt")

    return(sum(row_sums(matrix)))


def matrix_max():
    matrix = read_matrix("matrix.txt")

    return max(row_maxes(matrix))


def row_sums(matrix: list) -> list:
    return [sum(row) for row in matrix]


def row_maxes(matrix: list) -> list:
    return [max(row) for row in matrix]


# print(matrix_sum())

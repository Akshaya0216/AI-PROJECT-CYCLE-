import math

# =====================================================
# VALIDATION
# =====================================================

def validate_data(data):
    if not data:
        raise ValueError("Data cannot be empty")


# =====================================================
# STATISTICAL FUNCTIONS (Different formulas)
# =====================================================

def median(data):
    validate_data(data)
    data_sorted = sorted(data)
    n = len(data)

    if n % 2 == 0:
        return (data_sorted[n//2 - 1] + data_sorted[n//2]) / 2
    else:
        return data_sorted[n//2]


def mode(data):
    validate_data(data)
    freq = {}
    for x in data:
        freq[x] = freq.get(x, 0) + 1

    return max(freq, key=freq.get)


def data_range(data):
    validate_data(data)
    return max(data) - min(data)


def geometric_mean(data):
    validate_data(data)
    product = 1
    for x in data:
        product *= x
    return product ** (1/len(data))


def harmonic_mean(data):
    validate_data(data)
    n = len(data)
    return n / sum(1/x for x in data)


# =====================================================
# LINEAR ALGEBRA FUNCTIONS
# =====================================================

def matrix_addition(A, B):
    result = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        result.append(row)
    return result


def matrix_subtraction(A, B):
    result = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] - B[i][j])
        result.append(row)
    return result


def scalar_multiply(matrix, scalar):
    result = []
    for row in matrix:
        new_row = []
        for val in row:
            new_row.append(val * scalar)
        result.append(new_row)
    return result


def vector_dot_product(v1, v2):
    return sum(v1[i] * v2[i] for i in range(len(v1)))


def vector_magnitude(v):
    return math.sqrt(sum(x**2 for x in v))


# =====================================================
# EXAMPLE USAGE
# =====================================================

data = [5, 10, 15, 20, 25]

print("Median:", median(data))
print("Mode:", mode(data))
print("Range:", data_range(data))
print("Geometric Mean:", geometric_mean(data))
print("Harmonic Mean:", harmonic_mean(data))

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

print("Matrix Addition:", matrix_addition(A, B))
print("Matrix Subtraction:", matrix_subtraction(A, B))
print("Scalar Multiplication:", scalar_multiply(A, 2))

v1 = [1, 2, 3]
v2 = [4, 5, 6]

print("Dot Product:", vector_dot_product(v1, v2))
print("Vector Magnitude:", vector_magnitude(v1))
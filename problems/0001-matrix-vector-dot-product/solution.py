def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    row1 = len(a)
    col1 = len(a[0])
    
    if (row1 != len(b)):
        return -1
    
    res = []
    for i in range(row1):
        sum = 0
        for j in range(col1):
            sum += a[i][j] * b[j]
        res.append(sum)
    return res
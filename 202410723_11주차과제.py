import numpy as np

np.set_printoptions(precision=4, suppress=True, floatmode="fixed")

# 7-1
print("--- 실습 7-1 ---\n")
A = np.array([
    [2, 3],
    [3, -6]
], dtype=float)

# 특성다항식과 고유값 계산
poly_A = np.poly(A)
eigenvalues = np.linalg.eigvals(A)

# MATLAB 화면처럼 고유값을 -7, 3 순서로 정렬
eigenvalues = np.sort(eigenvalues)

print("poly(A) =")
print(poly_A)
print("\neig(A) =")
print(eigenvalues)


# 7-2
print("\n\n--- 실습 7-2 ---\n")
A = np.array([
    [3, 2],
    [3, -2]
], dtype=float)

# 고유값과 고유벡터 계산
eigenvalues, X = np.linalg.eig(A)

# MATLAB 화면처럼 고유값을 4, -3 순서로 정렬
order = np.argsort(eigenvalues)[::-1]
eigenvalues = eigenvalues[order]
X = X[:, order]

# 고유값을 대각행렬로 변환
lamda = np.diag(eigenvalues)

print("X =")
print(X)
print("\nlamda =")
print(lamda)


# 7-3
print("\n\n--- 실습 7-3 ---\n")
A = np.array([
    [3, -1, -1],
    [-12, 0, 5],
    [4, -2, -1]
], dtype=float)

# 고유값과 고유벡터 계산
eigenvalues, X = np.linalg.eig(A)

# MATLAB 화면처럼 고유값을 2, 1, -1 순서로 정렬
order = np.argsort(eigenvalues)[::-1]
eigenvalues = eigenvalues[order]
X = X[:, order]

# 고유값을 대각행렬로 변환
lamda = np.diag(eigenvalues)

print("X =")
print(X)
print("\nlamda =")
print(lamda)


# 7-4
print("\n\n--- 실습 7-4 ---\n")
A = np.array([
    [0, 0, 0],
    [0, 2, 5],
    [0, 0, -1]
], dtype=float)

# 고유값 계산
eigenvalues = np.linalg.eigvals(A)

print("eig(A) =")
print(eigenvalues)

A = np.array([
    [4, 0, 0],
    [0, 0, 0],
    [1, 0, -3]
], dtype=float)

# 고유값 계산
eigenvalues = np.linalg.eigvals(A)

print("\neig(A) =")
print(eigenvalues)
# This function was written during a math class and is used to find the threshold of a sequence (U[n+1] = 0.8U + 10).
def seuil_C11(s):
    N = 0
    U = 25
    while U <= s:
        N = N + 1
        U = 0.8 * U + 10
    return N
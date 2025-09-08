def es_divisible(n: int, d: int) -> int:
    if d == 0:
        return 0  
    if n % (2 * d) == 0:
        return 2
    elif n % d == 0:
        return 1
    else:
        return 0

print(es_divisible(20, 5))

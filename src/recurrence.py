def fast_power_iterative(base, power):
    if type(power) is not int:
        raise TypeError("power must be int")
    if power < 0:
        raise ValueError("power must be >= 0")
    answer = 1
    while power > 0:
        if power % 2 != 0:
            answer *= base
        base **= 2
        power //= 2
    return answer


def fast_power_recursive(base, power):
    if not (isinstance(power, int)):
        raise TypeError("power must be int")
    if power < 0:
        raise ValueError("power must be > 0")
    if power == 0:
        return 1
    half = fast_power_recursive(base, power // 2)
    if power % 2 == 0:
        return half**2
    else:
        return base * half * half

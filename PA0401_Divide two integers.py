##Question 1.1

def distribute_n(n: int, k: int) -> list[int] | None:
    if n < k:
        return None

    # Start with 1 in each of the k positions
    result = [1] * k
    remainder = n - k

    # Distribute the remaining amount
    for i in range(k):
        if remainder <= 0:
            break
        add = remainder
        result[i] += add
        remainder -= add

    return result

##Question 1.2

def pie_chart(percentages: list[float]) -> list[tuple[float, float]] | None:
    if not isinstance(percentages, list):
        return None

    total = sum(percentages)
    if abs(total - 100.0) > 1e-9:
        return None

    result: list[tuple[float, float]] = []
    for p in percentages:
        if not isinstance(p, (int, float)) or p < 0 or p > 100:
            return None
        share = p * 360.0 / 100.0
        result.append((p, share))

    return result


##Question 1.3

def school_trip(n):
  
    num_taxis = (n + 3) // 4  
    result = []
    # Number of taxis needed (ceiling division)
    
    for i in range(1, num_taxis + 1):
        # Distribute students as evenly as possible
        students = (n + num_taxis - i) // (num_taxis - i + 1)
        result.append((f"taxi {i}:", students))
        n -= students
    
    return result


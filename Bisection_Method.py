def square_root_bisection(number, tolerance=0.01, maxi=100):
    if number < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")
    
    if number == 0 or number == 1:
        print(f"The square root of {number} is {number}")
        return number
    
    low = 0
    high = number if number >= 1 else 1
    iterations = 0
    
    while (high - low) > tolerance and iterations < maxi:
        mid = (low + high) / 2
        if mid * mid < number:
            low = mid
        else:
            high = mid
        iterations += 1
    
    if (high - low) <= tolerance:
        root = (low + high) / 2
        print(f"The square root of {number} is approximately {root}")
        return root
    else:
        print(f"Failed to converge within {maxi} iterations")
        return None


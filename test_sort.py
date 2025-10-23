from sort import sort

def run_tests():
    test_cases = [
        ((50, 50, 50, 10), "STANDARD"),
        ((151, 10, 10, 5), "SPECIAL"),
        ((100, 100, 100, 5), "SPECIAL"),
        ((30, 30, 30, 20), "SPECIAL"),
        ((200, 200, 5, 25), "REJECTED"),
    ]

    for args, expected in test_cases:
        result = sort(*args)
        status = "PASS" if result == expected else f"FAIL (expected {expected})"
        print(f"sort{args} -> {result} {status}")

if __name__ == "__main__":
    run_tests()

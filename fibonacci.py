# fibbo.py

def get_fibb_sum(n):      # parameterized function
    a, b = 0, 1
    total = 0
    for _ in range(n):
        total += a
        a, b = b, a + b
    return total


def main():
    n = int(input("Enter the value of n: "))
    total = get_fibb_sum(n)
    print("Sum of Fibonacci Series:", total)


if __name__ == "__main__":
    main()
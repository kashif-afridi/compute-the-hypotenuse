import math


def calculate_hypotenuse(side_a: float, side_b: float) -> float:
    return math.sqrt(side_a ** 2 + side_b ** 2)


def main() -> None:
    side_a = float(input("Enter first side: "))
    side_b = float(input("Enter second side: "))
    
    hypotenuse = calculate_hypotenuse(side_a, side_b)
    print(f"Hypotenuse: {hypotenuse:.3f}")


if __name__ == "__main__":
    main()
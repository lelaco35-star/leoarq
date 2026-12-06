# LeoARQ - Architectural Area Calculator
# Licensed under the MIT License

def calculate_area(length, width):
    return length * width


def calculate_perimeter(length, width):
    return 2 * (length + width)


def calculate_volume(length, width, height):
    return length * width * height


def main():
    print("LeoARQ - Architectural Calculator")

    length = float(input("Length (m): "))
    width = float(input("Width (m): "))
    height = float(input("Height (m): "))

    print(f"Area: {calculate_area(length, width):.2f} m2")
    print(f"Perimeter: {calculate_perimeter(length, width):.2f} m")
    print(f"Volume: {calculate_volume(length, width, height):.2f} m3")


if __name__ == "__main__":
    main()

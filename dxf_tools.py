# LeoARQ - DXF Analysis Tool
# Licensed under the MIT License

from collections import Counter
import ezdxf


def analyze_dxf(filename):
    doc = ezdxf.readfile(filename)
    entities = list(doc.modelspace())

    types = Counter(e.dxftype() for e in entities)
    layers = Counter(e.dxf.layer for e in entities)

    return types, layers


def main():
    print("LeoARQ - DXF Analyzer")

    filename = input("DXF file path: ").strip()

    try:
        types, layers = analyze_dxf(filename)

        print("\nEntity types:")
        for name, count in types.items():
            print(f"{name}: {count}")

        print("\nDrawing layers:")
        for name, count in layers.items():
            print(f"{name}: {count}")

        print(f"\nTotal entities: {sum(types.values())}")

    except (OSError, ezdxf.DXFStructureError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()

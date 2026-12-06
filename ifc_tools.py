# LeoARQ - BIM/IFC Analysis Tool
# Licensed under the MIT License

import ifcopenshell


def analyze_ifc(filename):
    model = ifcopenshell.open(filename)

    categories = {
        "Walls": "IfcWall",
        "Columns": "IfcColumn",
        "Beams": "IfcBeam",
        "Slabs": "IfcSlab",
        "Doors": "IfcDoor",
        "Windows": "IfcWindow",
        "Stairs": "IfcStair",
        "Floors": "IfcBuildingStorey",
        "Spaces": "IfcSpace"
    }

    results = {}

    for name, ifc_type in categories.items():
        results[name] = len(model.by_type(ifc_type))

    return model.schema, results


def main():
    print("LeoARQ - BIM Model Analyzer")

    filename = input("IFC file path: ").strip()

    try:
        schema, results = analyze_ifc(filename)

        print(f"\nIFC Schema: {schema}")
        print("\nModel inventory:")

        for name, count in results.items():
            print(f"{name}: {count}")

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()

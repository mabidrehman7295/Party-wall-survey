import json
from datetime import datetime

class PropertySurvey:
    def __init__(self, property_type, square_feet, location_factor=1.0):
        self.property_type = property_type
        self.square_feet = square_feet
        self.location_factor = location_factor

    def calculate_cost(self):
        base_rate = {
            "residential": 1.2,
            "commercial": 2.0,
            "industrial": 2.8
        }

        rate = base_rate.get(self.property_type.lower(), 1.5)
        cost = self.square_feet * rate * self.location_factor
        return round(cost, 2)

    def generate_report(self):
        cost = self.calculate_cost()
        report = {
            "property_type": self.property_type,
            "square_feet": self.square_feet,
            "location_factor": self.location_factor,
            "estimated_cost": cost,
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        return report


def save_report(report, filename="survey_report.json"):
    with open(filename, "w") as f:
        json.dump(report, f, indent=4)
    print(f"Report saved as {filename}")


def main():
    print("Property Survey Cost Calculator")
    print("--------------------------------")

    property_type = input("Enter property type (residential/commercial/industrial): ")
    square_feet = float(input("Enter total square footage: "))
    location_factor = float(input("Enter location factor (1.0 = normal, 1.5 = high-cost area): "))

    survey = PropertySurvey(property_type, square_feet, location_factor)
    report = survey.generate_report()

    print("\nEstimated Survey Cost:", report["estimated_cost"])
    save_report(report)


if __name__ == "__main__":
    main()


import csv
import json


class ParkAnalyzer:

    def __init__(self, data):

        self.data = data

        self.summary_data = self.create_summary()

    def create_summary(self):

        parks = {}

        for row in self.data:

            park = row["Branch"]
            rating = row["Rating"]
            location = row["Reviewer_Location"]

            if park not in parks:

                parks[park] = {
                    "reviews": 0,
                    "positive": 0,
                    "total_score": 0,
                    "countries": set()
                }

            parks[park]["reviews"] += 1

            parks[park]["total_score"] += rating

            parks[park]["countries"].add(location)

            if rating >= 4:

                parks[park]["positive"] += 1

        summary = []

        for park, info in parks.items():

            average = (
                info["total_score"] /
                info["reviews"]
            )

            summary.append({
                "Park": park,
                "Reviews": info["reviews"],
                "Positive Reviews": info["positive"],
                "Average Score": round(average, 2),
                "Countries": len(info["countries"])
            })

        return summary

    def get_aggregated_data(self):

        return self.summary_data

    def export_to_txt(self, filename):

        if not filename.endswith(".txt"):

            filename += ".txt"

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                "Disneyland Review Summary\n\n"
            )

            for park in self.summary_data:

                for key, value in park.items():

                    file.write(
                        f"{key}: {value}\n"
                    )

                file.write("\n")

        return True

    def export_to_csv(self, filename):

        if not filename.endswith(".csv"):

            filename += ".csv"

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            fields = [
                "Park",
                "Reviews",
                "Positive Reviews",
                "Average Score",
                "Countries"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fields
            )

            writer.writeheader()

            writer.writerows(
                self.summary_data
            )

        return True

    def export_to_json(self, filename):

        if not filename.endswith(".json"):

            filename += ".json"

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.summary_data,
                file,
                indent=4
            )

        return True


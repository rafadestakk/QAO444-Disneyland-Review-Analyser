
import csv


def load_data(file_path):

    data = []

    try:

        with open(file_path, "r", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                try:
                    row["Rating"] = int(row["Rating"])
                except:
                    row["Rating"] = 0

                data.append(row)

        return data, len(data)

    except FileNotFoundError:

        print("File not found")
        return [], 0


def get_reviews_by_park(data, park_name):

    reviews = []

    for row in data:

        if row["Branch"].lower() == park_name.lower():

            reviews.append(row)

    return reviews


def get_review_count_by_park_and_location(data, park_name, location):

    count = 0

    for row in data:

        if row["Branch"].lower() == park_name.lower():

            if row["Reviewer_Location"].lower() == location.lower():

                count += 1

    return count


def get_average_score_by_park_and_year(data, park_name, year):

    total = 0
    count = 0

    for row in data:

        if row["Branch"].lower() == park_name.lower():

            if row["Year_Month"].startswith(year):

                total += row["Rating"]
                count += 1

    if count == 0:
        return None

    return total / count


def get_park_review_counts(data):

    parks = {}

    for row in data:

        park = row["Branch"]

        if park not in parks:
            parks[park] = 0

        parks[park] += 1

    results = []

    for park, count in parks.items():

        results.append((park, count))

    return results


def get_average_scores_per_park(data):

    parks = {}

    for row in data:

        park = row["Branch"]

        if park not in parks:

            parks[park] = {
                "total": 0,
                "count": 0
            }

        parks[park]["total"] += row["Rating"]
        parks[park]["count"] += 1

    averages = []

    for park, values in parks.items():

        average = values["total"] / values["count"]

        averages.append((park, average))

    return averages


def get_top_locations_by_avg_rating_for_park(data, park_name):

    locations = {}

    for row in data:

        if row["Branch"].lower() == park_name.lower():

            location = row["Reviewer_Location"]

            if location not in locations:

                locations[location] = {
                    "total": 0,
                    "count": 0
                }

            locations[location]["total"] += row["Rating"]
            locations[location]["count"] += 1

    results = []

    for location, values in locations.items():

        average = values["total"] / values["count"]

        results.append((location, average))

    results.sort(key=lambda x: x[1], reverse=True)

    return results[:10]


def get_average_rating_by_month_for_park(data, park_name):

    month_names = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    months = {}

    for row in data:

        if row["Branch"].lower() == park_name.lower():

            try:

                month_number = int(
                    row["Year_Month"].split("-")[1]
                )

                month = month_names[month_number - 1]

                if month not in months:

                    months[month] = {
                        "total": 0,
                        "count": 0
                    }

                months[month]["total"] += row["Rating"]
                months[month]["count"] += 1

            except:

                pass

    results = {}

    for month, values in months.items():

        results[month] = (
            values["total"] / values["count"]
        )

    return results


def get_average_score_per_park_by_location(data):

    parks = {}

    for row in data:

        park = row["Branch"]
        location = row["Reviewer_Location"]

        if park not in parks:

            parks[park] = {}

        if location not in parks[park]:

            parks[park][location] = {
                "total": 0,
                "count": 0
            }

        parks[park][location]["total"] += row["Rating"]
        parks[park][location]["count"] += 1

    results = {}

    for park, locations in parks.items():

        results[park] = []

        for location, values in locations.items():

            average = (
                values["total"] /
                values["count"]
            )

            results[park].append(
                (location, average)
            )

    return results


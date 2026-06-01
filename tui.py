
def display_title(title):

    line = "-" * len(title)

    print()
    print(line)
    print(title)
    print(line)
    print()


def confirm_data_load(row_count):

    print("Dataset loaded successfully.")
    print(f"Rows found: {row_count}")
    print()


def display_main_menu():

    print("Main Menu")
    print("[A] View Data")
    print("[B] Visualise Data")
    print("[C] Export Data")
    print("[X] Exit")

    choice = input("Select an option: ")

    return choice.upper()


def display_view_data_submenu_and_get_choice():

    print()
    print("View Data")
    print("[A] View Reviews by Park")
    print("[B] Count Reviews by Location")
    print("[C] Average Score by Year")
    print("[D] Average Score by Location")

    choice = input("Select an option: ")

    return choice.upper()


def display_visualise_data_submenu_and_get_choice():

    print()
    print("Visualise Data")
    print("[A] Reviews Per Park")
    print("[B] Average Scores")
    print("[C] Top 10 Locations")
    print("[D] Monthly Ratings")

    choice = input("Select an option: ")

    return choice.upper()


def display_export_menu_and_get_choice():

    print()
    print("Export Data")
    print("[T] TXT")
    print("[C] CSV")
    print("[J] JSON")

    choice = input("Select an option: ")

    return choice.upper()


def display_invalid_choice():

    print()
    print("Invalid choice.")
    print()


def display_exit_message():

    print()
    print("Goodbye!")
    print()


def display_message(message):

    print(message)
    print()


def display_error_message(message):

    print("Error:", message)
    print()


def confirm_choice(choice, menu_type):

    print()
    print(f"You selected: {choice}")
    print()


def get_park_name_input():

    return input("Enter park name: ")


def get_location_input():

    return input("Enter reviewer location: ")


def get_year_input():

    year = input("Enter year: ")

    return year


def get_filename_input():

    return input("Enter filename: ")


def display_reviews(reviews, park_name):

    print()
    print(f"Reviews for {park_name}")
    print()

    if len(reviews) == 0:

        print("No reviews found.")
        print()
        return

    for review in reviews:

        print("Rating:", review["Rating"])
        print("Date:", review["Year_Month"])
        print("Location:", review["Reviewer_Location"])
        print("-" * 20)

    print()


def display_review_count(count, park_name, location):

    print()
    print(
        f"{park_name} has {count} review(s) from {location}"
    )
    print()


def display_average_score(avg_score, park_name, year):

    print()

    if avg_score is None:

        print("No results found.")

    else:

        print(
            f"Average score for {park_name} in {year}: "
            f"{avg_score:.2f}"
        )

    print()


def display_average_scores_per_park_by_location(data):

    print()

    for park, locations in data.items():

        print(park)

        for location, score in locations:

            print(
                f"  {location}: {score:.2f}"
            )

        print()


def display_export_success_message(filename):

    print()
    print(f"File exported: {filename}")
    print()


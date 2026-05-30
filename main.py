
import tui
import process
import visual
import oop_exporter


def main():

    tui.display_title("Disneyland Review Analyser")

    data, row_count = process.load_data("disneyland_reviews.csv")

    if len(data) == 0:
        tui.display_error_message("Could not load the dataset.")
        return

    tui.confirm_data_load(row_count)

    running = True

    while running:

        choice = tui.display_main_menu()

        if choice == "A":

            view_choice = tui.display_view_data_submenu_and_get_choice()

            if view_choice == "A":

                park = tui.get_park_name_input()

                reviews = process.get_reviews_by_park(data, park)

                tui.display_reviews(reviews, park)

            elif view_choice == "B":

                park = tui.get_park_name_input()
                location = tui.get_location_input()

                count = process.get_review_count_by_park_and_location(
                    data,
                    park,
                    location
                )

                tui.display_review_count(
                    count,
                    park,
                    location
                )

            elif view_choice == "C":

                park = tui.get_park_name_input()
                year = tui.get_year_input()

                average = process.get_average_score_by_park_and_year(
                    data,
                    park,
                    year
                )

                tui.display_average_score(
                    average,
                    park,
                    year
                )

            elif view_choice == "D":

                results = process.get_average_score_per_park_by_location(
                    data
                )

                tui.display_average_scores_per_park_by_location(
                    results
                )

            else:
                tui.display_invalid_choice()

        elif choice == "B":

            visual_choice = tui.display_visualise_data_submenu_and_get_choice()

            if visual_choice == "A":

                park_data = process.get_park_review_counts(data)

                labels = []
                sizes = []

                for park, count in park_data:
                    labels.append(park)
                    sizes.append(count)

                visual.plot_pie_chart(
                    labels,
                    sizes,
                    "Reviews Per Park"
                )

            elif visual_choice == "B":

                averages = process.get_average_scores_per_park(data)

                parks = []
                scores = []

                for park, score in averages:
                    parks.append(park)
                    scores.append(score)

                visual.plot_bar_chart(
                    parks,
                    scores,
                    "Average Scores Per Park",
                    "Park",
                    "Average Rating"
                )

            elif visual_choice == "C":

                park = tui.get_park_name_input()

                locations = process.get_top_locations_by_avg_rating_for_park(
                    data,
                    park
                )

                names = []
                ratings = []

                for location, rating in locations:
                    names.append(location)
                    ratings.append(rating)

                visual.plot_bar_chart(
                    names,
                    ratings,
                    "Top 10 Locations",
                    "Location",
                    "Average Rating"
                )

            elif visual_choice == "D":

                park = tui.get_park_name_input()

                month_data = process.get_average_rating_by_month_for_park(
                    data,
                    park
                )

                months = list(month_data.keys())
                ratings = list(month_data.values())

                visual.plot_bar_chart(
                    months,
                    ratings,
                    "Average Rating By Month",
                    "Month",
                    "Rating"
                )

            else:
                tui.display_invalid_choice()

        elif choice == "C":

            export_choice = tui.display_export_menu_and_get_choice()

            filename = tui.get_filename_input()

            analyzer = oop_exporter.ParkAnalyzer(data)

            if export_choice == "T":

                analyzer.export_to_txt(filename)

            elif export_choice == "C":

                analyzer.export_to_csv(filename)

            elif export_choice == "J":

                analyzer.export_to_json(filename)

            else:

                tui.display_invalid_choice()
                continue

            tui.display_export_success_message(filename)

        elif choice == "X":

            tui.display_exit_message()
            running = False

        else:

            tui.display_invalid_choice()


if __name__ == "__main__":
    main()



import matplotlib.pyplot as plt


def plot_pie_chart(labels, sizes, title):

    if len(sizes) == 0:

        print("No data available")
        return

    plt.figure(figsize=(6, 6))

    plt.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%"
    )

    plt.title(title)

    plt.show()


def plot_bar_chart(
    x_labels,
    y_values,
    title,
    x_label,
    y_label
):

    if len(x_labels) == 0:

        print("No data available")
        return

    plt.figure(figsize=(8, 5))

    plt.bar(
        x_labels,
        y_values
    )

    plt.title(title)

    plt.xlabel(x_label)

    plt.ylabel(y_label)

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()


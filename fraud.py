import pandas as pd
from pywaffle import Waffle
import matplotlib.pyplot as plt
import json

# sources:
# - https://www.insee.fr/fr/statistiques/8574492#titre-bloc-15
# - https://fr.statista.com/infographie/29761/comparaison-fraude-fiscale-fraude-sociale-montants-detectes-et-estimes/
# - https://medium.com/data-science/9-visualizations-to-show-proportions-or-percentages-instead-of-a-pie-chart-4e8d81617451

maximalist_fraud_social = True
maximalist_social_frand = True

TOTAL = 670


colors = {
    "Fraude fiscale (estimée)": "red",
    "Fraude fiscale (détectée)": "green",
    "Fraude sociale (estimée)": "pink",
    "Fraude sociale (détectée)": "lightgreen",
}

with open("data.json", "r", encoding="utf-8") as file:
    df = pd.DataFrame(json.load(file))

df["percent"] = df["amount"] / TOTAL
df["color"] = df["name"].apply(colors.get)
df = df.sort_values("name")


def plot_percentages(
    df,
    value_name: str,
    label_name: str,
    palette: list[str],
):
    plt.rcParams["savefig.facecolor"] = "white"

    n_colors = len(df)

    fig, axes = plt.subplots(
        nrows=n_colors,
        ncols=1,
        figsize=(12, 4 * n_colors),
    )

    for value, label, color, ax in zip(
        df[value_name],
        df[label_name],
        palette,
        axes,
    ):
        ax.figure(
            FigureClass=Waffle,
            rows=5,
            columns=20,
            values=[value, 100 - float(value)],
            colors=[color, "gainsboro"],
            labels=[f"{label} ({round(value * 100, 1)}%)" + " %", ""],
            legend={
                "loc": "upper right",
                "bbox_to_anchor": (1.42, 1),
                "fontsize": 14,
            },
        )
        ax.tight_layout()

    return fig, axes


# print(df.head(10))
# print

# fig = plt.figure(
#     FigureClass=Waffle,
#     rows=10,
#     columns=25,
#     # rows=20,
#     # columns=50,
#     values=df["percent"],
#     labels=df["name"].to_list(),
#     colors=df["color"].to_list(),
#     figsize=(15, 6),
#     legend={
#         "loc": "upper right",
#         "bbox_to_anchor": (1.32, 1),
#     },
# )

plt.tight_layout()
# plt.show()

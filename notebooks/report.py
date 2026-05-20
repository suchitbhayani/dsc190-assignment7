import marimo

__generated_with = "0.23.6"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    import matplotlib.pyplot as plt
    import pandas as pd

    return pd, plt


@app.cell
def _(mo, pd, plt):
    events = pd.read_csv("data/features/events.csv")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(events["duration_minutes"], bins=30, edgecolor="white")
    ax.set_xlabel("duration_minutes")
    ax.set_ylabel("count")
    ax.set_title("Distribution of event durations (minutes)")

    mo.mpl.interactive(fig)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()

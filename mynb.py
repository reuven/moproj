import marimo

__generated_with = "0.20.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    import pandas as pd

    return (pd,)


@app.cell
def _(pd):
    filename = 'taxi.csv'

    df = pd.read_csv(filename)
    return (df,)


@app.cell
def _(df, pd):
    (
        df
        .loc[pd.col('passenger_count') > 1]
        [['trip_distance', 'total_amount']]
        .mean()
    )
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()

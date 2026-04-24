import marimo

__generated_with = "0.21.1"
app = marimo.App(width="full")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    https://youtu.be/aBEkINl2ed4?si=P1wdcht-26DpBVLm
    """)
    return


@app.cell
def _():
    import folium
    from pathlib import Path
    import polars as pl
    import osmnx as ox 

    return Path, folium, pl


@app.cell
def _(Path, pl):

    def read_data(path: Path):
        try:
            print(f"[INFO] Reading data from {path}")
            return pl.read_csv(path)
        except Exception as e:
            print(f"[ERROR] Error reading data from {path}")
            raise e


    if __name__ == "__main__":
        DATA_DIR = Path("data")
        SB_DATA = DATA_DIR / "sb_stores.csv"

        print(SB_DATA)

        df = read_data(SB_DATA)

        print(df)

    return (df,)


@app.cell
def _(df):
    df.columns
    return


@app.cell
def _(df):
    df.select("City").unique()
    return


@app.cell
def _(df):
    df.group_by("City").len().sort("len", descending=True)
    return


@app.cell
def _():
    CITY = "New York"
    INTERESTED_COLS = ["City", "Street Address", "x", "y"]
    return CITY, INTERESTED_COLS


@app.cell
def _(CITY, INTERESTED_COLS, df, pl):
    df_NY = (df
        .filter(pl.col("City")==CITY)
        .with_row_index(name="id")
        .rename({"Latitude": "y", "Longitude": "x"})
        .select(["id"]+INTERESTED_COLS)
        .with_columns(
                pl.when(pl.col("id")==0)
                    .then(pl.lit("black"))
                    .otherwise(pl.lit("red")).alias("color")
        ))

    df_NY
    return (df_NY,)


@app.cell
def _(df_NY, pl):
    start = df_NY.filter(pl.col("id")==0).select(["y", "x"]).row(0)
    print(f"Starting point: {start}")
    return (start,)


@app.cell
def _(df_NY, folium, start):
    map = folium.Map(location=start, tiles="cartodbpositron", zoom_start=12)

    for row in df_NY.iter_rows(named=True):
        folium.CircleMarker(location=[row["y"], row["x"]],
                           color=row["color"],
                           fill=True,
                           radius=5).add_to(map)
    return (map,)


@app.cell
def _(map):
    map
    return


@app.cell
def _():
    # G=ox.graph_from_point(start, dist=10, network_type="drive")
    # G=ox.add_edge_speeds(G)
    # G=ox.add_edge_travel_times(G)
    # fig, ax = ox.plot_graph(G, bgcolor="white", node_size=3, node_color="red", figsize=(16,8))
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()

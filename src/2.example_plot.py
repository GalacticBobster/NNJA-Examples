from nnja_ai import DataCatalog
import matplotlib.pyplot as plt

catalog = DataCatalog(mirror="gcp_brightband")

amsu_ds = catalog["amsua-1bamua-NC021023"]
amsu_ds = amsu_ds.sel(time=slice("2021-01-01", "2021-01-01"))
plot_col = "BRITCSTC.TMBR_00001"
amsu_ds_sub = amsu_ds.sel(variables=["LAT", "LON", plot_col])
df = amsu_ds_sub.load_dataset(backend="pandas")

def plot_df(df, plot_col):
    fig, ax = plt.subplots(figsize=(15, 10))
    subsample = 2
    ax.scatter(df["LON"][::subsample], df["LAT"][::subsample], s=2, c=df[plot_col][::subsample], cmap="viridis")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.set_title(f"AMSU Brightness Temperature for {plot_col}")
    plt.show()


plot_df(df, plot_col)






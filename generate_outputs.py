"""Utility to generate summary.csv and top10 plot used by tests.

Run from the repository root (this file will create files/output/summary.csv
and files/plots/top10_drivers.png).
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    inp = os.path.join("files", "input")
    drivers_fp = os.path.join(inp, "drivers.csv")
    timesheet_fp = os.path.join(inp, "timesheet.csv")

    drivers = pd.read_csv(drivers_fp, sep=",")
    timesheet = pd.read_csv(timesheet_fp, sep=",")

    # compute sums grouped by driverId
    sum_timesheet = timesheet.groupby("driverId").sum()

    # Merge with driver names
    summary = pd.merge(
        sum_timesheet.reset_index(),
        drivers[["driverId", "name"]],
        on="driverId",
    )

    out_dir = os.path.join("files", "output")
    os.makedirs(out_dir, exist_ok=True)
    summary_fp = os.path.join(out_dir, "summary.csv")
    summary.to_csv(summary_fp, sep=",", header=True, index=False)

    # Create top10 plot
    top10 = summary.sort_values(by="miles-logged", ascending=False).head(10)
    top10 = top10.set_index("name")

    plt.figure(figsize=(8, 6))
    top10["miles-logged"].plot.barh(color="tab:orange", alpha=0.6)
    plt.gca().invert_yaxis()
    plt.gca().get_xaxis().set_major_formatter(
        matplotlib.ticker.FuncFormatter(lambda x, p: format(int(x), ","))
    )
    plt.xticks(rotation=90)
    plt.gca().spines["left"].set_color("lightgray")
    plt.gca().spines["bottom"].set_color("gray")
    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plots_dir = os.path.join("files", "plots")
    os.makedirs(plots_dir, exist_ok=True)
    plot_fp = os.path.join(plots_dir, "top10_drivers.png")
    plt.savefig(plot_fp, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    main()

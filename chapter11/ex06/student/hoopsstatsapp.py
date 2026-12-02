"""
File: hoopstatsapp.py

The application for analyzing basketball stats.
"""

from hoopstatsview import HoopStatsView
import pandas as pd

def cleanStats(frame):
    """Splits the FG, 3PT, and FT columns into makes and attempts
    columns (FGM/FGA, 3PM/3PA, FTM/FTA) and returns the cleaned frame."""
    columns = {"FG": ("FGM", "FGA"),
               "3PT": ("3PM", "3PA"),
               "FT": ("FTM", "FTA")}

    for name, (makes, attempts) in columns.items():
        position = frame.columns.get_loc(name)
        split = frame[name].str.split("-", expand=True).astype(int)
        frame = frame.drop(columns=name)
        frame.insert(position, makes, split[0])
        frame.insert(position + 1, attempts, split[1])
    return frame

def main():
    """Creates the data frame and view and starts the app."""
    frame = pd.read_csv("cleanbrogdonstats.csv")
    frame = cleanStats(frame)
    HoopStatsView(frame).mainloop()

if __name__ == "__main__":
    main()
import os

import matplotlib.pyplot as plt
import seaborn as sns

from matplotlib.animation import (
    FuncAnimation,
    PillowWriter
)


def run_animations(df):

    print("Generating GIF animations...")

    # ==========================================
    # CREATE OUTPUT FOLDER
    # ==========================================
    os.makedirs("outputs", exist_ok=True)

    
    # 1. ANIMATED HISTOGRAM (CGPA)
    
    fig, ax = plt.subplots(figsize=(8, 5))

    cgpa_values = (
        df["CGPA"]
        .sort_values()
        .reset_index(drop=True)
    )

    def update_hist(frame):

        ax.clear()

        ax.hist(
            cgpa_values[:frame + 1],
            bins=10
        )

        ax.set_title(
            "Animated CGPA Distribution"
        )

        ax.set_xlabel("CGPA")
        ax.set_ylabel("Count")

    anim = FuncAnimation(
        fig,
        update_hist,
        frames=len(cgpa_values),
        repeat=False
    )

    anim.save(
        "outputs/animated_histogram.gif",
        writer=PillowWriter(fps=10)
    )

    plt.close()

    
    # 2. ANIMATED SCATTERPLOT
    
    fig, ax = plt.subplots(figsize=(8, 5))

    x = (
        df["Experience_Years"]
        .reset_index(drop=True)
    )

    y = (
        df["CGPA"]
        .reset_index(drop=True)
    )

    def update_scatter(frame):

        ax.clear()

        ax.scatter(
            x[:frame + 1],
            y[:frame + 1]
        )

        ax.set_title(
            "CGPA vs Experience Animation"
        )

        ax.set_xlabel(
            "Experience Years"
        )

        ax.set_ylabel("CGPA")

    anim2 = FuncAnimation(
        fig,
        update_scatter,
        frames=len(df),
        repeat=False
    )

    anim2.save(
        "outputs/animated_scatter.gif",
        writer=PillowWriter(fps=10)
    )

    plt.close()

    
    # 3. ANIMATED LINE GRAPH
    
    fig, ax = plt.subplots(figsize=(8, 5))

    sorted_df = (
        df.sort_values(
            "Experience_Years"
        )
        .reset_index(drop=True)
    )

    x_line = sorted_df["Experience_Years"]

    y_line = sorted_df["Interview_Score"]

    def update_line(frame):

        ax.clear()

        ax.plot(
            x_line[:frame + 1],
            y_line[:frame + 1]
        )

        ax.set_title(
            "Interview Score Trend"
        )

        ax.set_xlabel(
            "Experience Years"
        )

        ax.set_ylabel(
            "Interview Score"
        )

    anim3 = FuncAnimation(
        fig,
        update_line,
        frames=len(sorted_df),
        repeat=False
    )

    anim3.save(
        "outputs/animated_line.gif",
        writer=PillowWriter(fps=10)
    )

    plt.close()

    
    # 4. ANIMATED HEATMAP
    
    fig, ax = plt.subplots(figsize=(10, 8))

    numeric_df = df.select_dtypes(
        include="number"
    )

    correlation_matrix = numeric_df.corr()

    columns = correlation_matrix.columns

    def update_heat(frame):

        ax.clear()

        mask = [[True] * len(columns) for _ in range(len(columns))]

        for i in range(frame + 1):
            for j in range(frame + 1):
                if i < len(columns) and j < len(columns):
                    mask[i][j] = False

        sns.heatmap(
            correlation_matrix,
            annot=True,
            cmap="coolwarm",
            mask=mask,
            vmin=-1,
            vmax=1,
            ax=ax
        )

        ax.set_title(
            "Animated Correlation Heatmap"
        )

    anim4 = FuncAnimation(
        fig,
        update_heat,
        frames=len(columns),
        repeat=False
    )

    anim4.save(
        "outputs/animated_heatmap.gif",
        writer=PillowWriter(fps=1)
    )

    plt.close()
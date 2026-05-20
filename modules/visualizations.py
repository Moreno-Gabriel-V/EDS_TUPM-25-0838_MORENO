import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


def run_visualizations(df):

    print("Generating visualizations...")

    # ==========================================
    # CREATE OUTPUT FOLDER
    # ==========================================
    os.makedirs("outputs", exist_ok=True)

    # ==========================================
    # 1. HISTOGRAM
    # ==========================================
    plt.figure(figsize=(8, 5))

    df["CGPA"].hist()

    plt.title("CGPA Distribution")
    plt.xlabel("CGPA")
    plt.ylabel("Count")

    plt.savefig("outputs/histogram.png")
    plt.close()

    # ==========================================
    # 2. BOXPLOT
    # ==========================================
    plt.figure(figsize=(8, 5))

    sns.boxplot(x=df["Experience_Years"])

    plt.title("Experience Distribution")

    plt.savefig("outputs/boxplot.png")
    plt.close()

    # ==========================================
    # 3. SCATTER PLOT
    # ==========================================
    plt.figure(figsize=(8, 5))

    plt.scatter(df["CGPA"], df["Interview_Score"])

    plt.title("CGPA vs Interview Score")
    plt.xlabel("CGPA")
    plt.ylabel("Interview Score")

    plt.savefig("outputs/scatterplot.png")
    plt.close()

    # ==========================================
    # 4. HEATMAP
    # ==========================================
    plt.figure(figsize=(10, 8))

    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True
    )

    plt.title("Correlation Heatmap")

    plt.savefig("outputs/heatmap.png")
    plt.close()

    # ==========================================
    # 5. CONFIDENCE SCORE + LABELS
    # ==========================================
    df["confidence_score"] = np.random.uniform(
        0.50,
        1.00,
        len(df)
    )

    def confidence_label(score):

        if score >= 0.85:
            return "High"

        elif score >= 0.70:
            return "Medium"

        else:
            return "Low"

    df["confidence_level"] = (
        df["confidence_score"]
        .apply(confidence_label)
    )

    # ==========================================
    # SAVE DATAFRAME
    # ==========================================
    df.to_csv(
        "outputs/df_with_confidence.csv",
        index=False
    )

    # ==========================================
    # 6. CONFIDENCE LEVEL DISTRIBUTION
    # ==========================================
    plt.figure(figsize=(8, 5))

    ax = sns.countplot(
        x=df["confidence_level"],
        hue=df["confidence_level"],
        legend=False
    )

    plt.title("Confidence Level Distribution")
    plt.xlabel("Confidence Level")
    plt.ylabel("Count")

    # ADD VALUES ABOVE BARS
    for container in ax.containers:
        ax.bar_label(container)

    plt.savefig(
        "outputs/confidence_level_distribution.png"
    )

    plt.close()

    # ==========================================
    # 7. CONFIDENCE SCORE HISTOGRAM
    # ==========================================
    plt.figure(figsize=(8, 5))

    plt.hist(
        df["confidence_score"],
        bins=10
    )

    plt.title("Confidence Score Histogram")
    plt.xlabel("Confidence Score")
    plt.ylabel("Frequency")

    plt.savefig(
        "outputs/confidence_score_histogram.png"
    )

    plt.close()

    # ==========================================
    # 8. CONFIDENCE VS CGPA SCATTER
    # ==========================================
    plt.figure(figsize=(8, 5))

    plt.scatter(
        df["CGPA"],
        df["confidence_score"]
    )

    plt.title("CGPA vs Confidence Score")
    plt.xlabel("CGPA")
    plt.ylabel("Confidence Score")

    plt.savefig(
        "outputs/confidence_vs_cgpa.png"
    )

    plt.close()

    # ==========================================
    # 9. PLOTLY LINE GRAPH
    # ==========================================
    fig1 = px.line(
        df,
        x="Experience_Years",
        y="CGPA",
        color="Gender",
        title="CGPA Trend by Experience"
    )

    fig1.write_html(
        "outputs/cgpa_trend.html"
    )

    # ==========================================
    # 10. PLOTLY SCATTER (ANIMATED)
    # ==========================================
    fig2 = px.scatter(
        df,
        x="Experience_Years",
        y="Skills_Score",
        animation_frame="Education_Level",
        color="Gender",
        size="Interview_Score",
        title="Skills Growth over Experience"
    )

    fig2.write_html(
        "outputs/skills_growth_animation.html"
    )

    # ==========================================
    # 11. PLOTLY BAR (ANIMATED)
    # ==========================================
    fig3 = px.bar(
        df,
        x="Job_Applied",
        y="Skills_Score",
        color="Final_Decision",
        animation_frame="Company",
        title="Job Applications vs Skills"
    )

    fig3.write_html(
        "outputs/job_applications_animation.html"
    )

    print("All visualizations saved in outputs folder")
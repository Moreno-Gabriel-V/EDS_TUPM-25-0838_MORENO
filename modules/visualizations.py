import os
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

    plt.scatter(
        df["CGPA"],
        df["Interview_Score"]
    )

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
    # 5. PLOTLY LINE GRAPH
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
    # 6. PLOTLY ANIMATED SCATTER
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
    # 7. PLOTLY ANIMATED BAR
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
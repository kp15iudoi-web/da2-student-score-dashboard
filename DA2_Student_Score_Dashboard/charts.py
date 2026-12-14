from io import BytesIO
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

def distribution_png(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    if not df.empty:
        sns.histplot(data=df, x="total_score", bins=10, kde=True, ax=ax)
    ax.set(title="Phân phối điểm tổng kết", xlabel="Điểm tổng kết", ylabel="Số sinh viên")
    fig.tight_layout()
    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=140)
    plt.close(fig)
    buffer.seek(0)
    return buffer

def classification_chart_html(df):
    if df.empty:
        return "<p>Chưa có dữ liệu để vẽ biểu đồ.</p>"
    counts = (df["classification"].astype(str).value_counts()
              .rename_axis("classification").reset_index(name="count"))
    fig = px.bar(counts, x="classification", y="count", color="classification",
                 title="Số sinh viên theo xếp loại")
    fig.update_layout(showlegend=False, height=400)
    return fig.to_html(full_html=False, include_plotlyjs="cdn")

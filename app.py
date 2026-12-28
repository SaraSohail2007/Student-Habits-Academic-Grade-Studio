import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from style import apply_style

st.set_page_config(
    page_title="Student Habits & Grade Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_style()

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "student_data.csv"
MODEL_PATH = BASE_DIR / "grade_pipeline.joblib"
METRICS_PATH = BASE_DIR / "model_metrics.json"

missing_files = [p.name for p in (DATA_PATH, MODEL_PATH, METRICS_PATH) if not p.exists()]
if missing_files:
    st.error(
        f"Missing required files: **{', '.join(missing_files)}**. "
        "Please run `ML_Pipeline.ipynb` completely to generate `grade_pipeline.joblib` and `model_metrics.json`."
    )
    st.stop()

@st.cache_data
def load_dataset():
    data = pd.read_csv(DATA_PATH)
    tier_map = {"A": "High", "B": "High", "C": "Medium", "D": "Low", "F": "Low"}
    data["grade_tier"] = data["grade"].map(tier_map)
    return data

@st.cache_resource
def load_pipeline():
    return joblib.load(MODEL_PATH)

@st.cache_data
def load_metrics():
    with open(METRICS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

df = load_dataset()
model = load_pipeline()
metrics_data = load_metrics()

st.markdown("""
<div class="hero-banner">
    <div style="font-size:2rem; font-weight:800; letter-spacing:-0.4px;">
        ✨ Student Habits & Academic Grade Studio
    </div>
    <div style="font-size:1.02rem; opacity:0.95; margin-top:0.35rem;">
        End-to-End Scikit-learn Pipeline • 3-Tier Grade Prediction (High / Medium / Low) &amp; Cohort Insights
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("### 🎛️ Student Habit Controls")
st.sidebar.caption("Adjust habits and background inputs to update predictions and graphs live.")

study_hours = st.sidebar.slider("📚 Study Hours / Day", 1.0, 10.0, 6.0, 0.1)
attendance = st.sidebar.slider("🏫 Attendance (%)", 40.0, 100.0, 82.0, 0.5)
participation = st.sidebar.slider("🙋 Participation Score", 10.0, 100.0, 70.0, 0.5)
sleep_hours = st.sidebar.slider("😴 Sleep Hours / Day", 4.0, 9.0, 7.0, 0.1)

st.sidebar.markdown("---")
gender = st.sidebar.selectbox("👤 Gender", ["Female", "Male"])
internet_access = st.sidebar.radio("🌐 Internet Access", ["Yes", "No"], horizontal=True)
extra_classes = st.sidebar.radio("📖 Extra Classes", ["Yes", "No"], horizontal=True)
parent_education = st.sidebar.selectbox(
    "🎓 Parent Education",
    ["High School", "Bachelor", "Master", "PhD"],
    index=1
)

input_df = pd.DataFrame([{
    "gender": gender,
    "study_hours_per_day": study_hours,
    "attendance_percentage": attendance,
    "participation_score": participation,
    "internet_access": internet_access,
    "extra_classes": extra_classes,
    "parent_education": parent_education,
    "sleep_hours": sleep_hours
}])

prediction = model.predict(input_df)[0]
probabilities = model.predict_proba(input_df)[0]
classes = model.classes_

tier_order = ["High", "Medium", "Low"]
prob_df = pd.DataFrame({
    "Tier": classes,
    "Prediction Probability (%)": np.round(probabilities * 100, 2)
})
prob_df["sort_key"] = prob_df["Tier"].apply(lambda t: tier_order.index(t) if t in tier_order else 99)
prob_df = prob_df.sort_values("sort_key").drop(columns=["sort_key"])

avg_study = df["study_hours_per_day"].mean()
avg_att = df["attendance_percentage"].mean()
avg_part = df["participation_score"].mean()
avg_sleep = df["sleep_hours"].mean()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("🏆 Predicted Tier", prediction)
k2.metric("📚 Study / Day", f"{study_hours:.1f}h", f"{study_hours - avg_study:+.1f}h vs avg")
k3.metric("🏫 Attendance", f"{attendance:.1f}%", f"{attendance - avg_att:+.1f}% vs avg")
k4.metric("🙋 Participation", f"{participation:.1f}", f"{participation - avg_part:+.1f} vs avg")
k5.metric("😴 Sleep / Day", f"{sleep_hours:.1f}h", f"{sleep_hours - avg_sleep:+.1f}h vs avg")

st.write("")

def style_fig(fig, height=380):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0.45)",
        font=dict(color="#0f172a", family="Plus Jakarta Sans, sans-serif"),
        margin=dict(t=48, b=25, l=25, r=25)
    )
    return fig

num_cols = ["study_hours_per_day", "attendance_percentage", "participation_score", "sleep_hours"]
cat_cols = ["gender", "internet_access", "extra_classes", "parent_education"]
ohe_cols = (
    model.named_steps["preprocessor"]
    .named_transformers_["cat"]
    .named_steps["encoder"]
    .get_feature_names_out(cat_cols)
    .tolist()
)
feat_names = num_cols + ohe_cols
imp_vals = model.named_steps["model"].feature_importances_
imp_df = pd.DataFrame({"Feature": feat_names, "Importance": imp_vals}).sort_values("Importance", ascending=True)
top_feature = imp_df.iloc[-1]["Feature"]

tab1, tab2, tab3, tab4 = st.tabs([
    "🔮 Live Prediction & Radar",
    "🌈 Colorful Habit Explorer",
    "🧠 Model & Feature Weights",
    "📈 Student Performance Insights"
])

with tab1:
    c_left, c_right = st.columns([1.05, 1.35], gap="large")

    with c_left:
        top_prob = prob_df.loc[prob_df["Tier"] == prediction, "Prediction Probability (%)"].values[0]
        st.markdown(f"""
        <div class="grade-showcase">
            <div style="font-size:0.85rem; letter-spacing:1.4px; text-transform:uppercase; color:#c7d2fe;">
                Predicted Tier (High: A/B • Medium: C • Low: D/F)
            </div>
            <div class="grade-big">{prediction}</div>
            <div style="font-size:1rem; color:#f1f5f9;">
                Prediction Probability: <b>{top_prob:.1f}%</b>
            </div>
            <div style="font-size:0.78rem; color:#cbd5e1; margin-top:0.35rem;">
                Model probability estimate from habit features (not a guaranteed outcome)
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        fig_bar = px.bar(
            prob_df,
            x="Tier",
            y="Prediction Probability (%)",
            text="Prediction Probability (%)",
            color="Tier",
            color_discrete_sequence=["#10b981", "#3b82f6", "#f59e0b"],
            title="Prediction Probability by Tier (%)"
        )
        fig_bar.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig_bar.update_layout(yaxis_range=[0, 108], showlegend=False)
        st.plotly_chart(style_fig(fig_bar, height=340), width="stretch")

    with c_right:
        cats = ["Study Hours", "Attendance %", "Participation", "Sleep Hours"]
        s_vals = [(study_hours / 10.0) * 100, attendance, participation, (sleep_hours / 9.0) * 100]
        a_vals = [(avg_study / 10.0) * 100, avg_att, avg_part, (avg_sleep / 9.0) * 100]

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=s_vals + [s_vals[0]],
            theta=cats + [cats[0]],
            fill="toself",
            name="Selected Student",
            line=dict(color="#ec4899", width=3),
            fillcolor="rgba(236, 72, 153, 0.25)"
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=a_vals + [a_vals[0]],
            theta=cats + [cats[0]],
            fill="toself",
            name=f"Cohort Average (n={len(df):,})",
            line=dict(color="#06b6d4", width=2.5),
            fillcolor="rgba(6, 182, 212, 0.18)"
        ))
        fig_radar.update_layout(
            polar=dict(
                bgcolor="rgba(255,255,255,0.45)",
                radialaxis=dict(visible=True, range=[0, 100], gridcolor="rgba(15,23,42,0.12)")
            ),
            title="Habit Balance Radar (Normalized 0–100)",
            legend=dict(orientation="h", yanchor="bottom", y=-0.18, xanchor="center", x=0.5)
        )
        st.plotly_chart(style_fig(fig_radar, height=410), width="stretch")

        st.markdown('<div class="glass-box">', unsafe_allow_html=True)
        st.markdown(f"**💡 Cohort Comparison & Feature Note (Top Feature: `{top_feature}`)**")
        notes = []
        if attendance < avg_att:
            notes.append(f"Attendance (**{attendance:.1f}%**) is below the cohort mean (**{avg_att:.1f}%**).")
        if participation < avg_part:
            notes.append(f"Participation score (**{participation:.1f}**) is below the cohort mean (**{avg_part:.1f}**).")
        if study_hours < avg_study:
            notes.append(f"Study hours (**{study_hours:.1f}h/day**) are below the cohort mean (**{avg_study:.1f}h/day**).")
        if sleep_hours < avg_sleep:
            notes.append(f"Sleep hours (**{sleep_hours:.1f}h/day**) are below the cohort mean (**{avg_sleep:.1f}h/day**).")
        if notes:
            for n_item in notes:
                st.markdown(f"- {n_item}")
        else:
            st.markdown("- All four numeric habits are at or above the cohort mean.")
        st.caption("Comparisons reflect dataset averages and model associations, not guaranteed cause-and-effect.")
        st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    g1, g2 = st.columns(2, gap="large")

    with g1:
        t_counts = df["grade_tier"].value_counts().reindex(tier_order).dropna().reset_index()
        t_counts.columns = ["Tier", "Count"]
        fig_tc = px.bar(
            t_counts, x="Tier", y="Count", text="Count", color="Tier",
            color_discrete_sequence=["#10b981", "#3b82f6", "#f59e0b"],
            title="3-Tier Grade Counts Across Dataset"
        )
        fig_tc.update_traces(textposition="outside")
        fig_tc.update_layout(showlegend=False)
        st.plotly_chart(style_fig(fig_tc, height=370), width="stretch")

    with g2:
        fig_att = px.box(
            df, x="grade_tier", y="attendance_percentage",
            category_orders={"grade_tier": tier_order}, color="grade_tier",
            color_discrete_sequence=["#10b981", "#3b82f6", "#f59e0b"],
            title="Attendance % Distribution by Tier"
        )
        fig_att.update_layout(showlegend=False)
        st.plotly_chart(style_fig(fig_att, height=370), width="stretch")

    g3, g4 = st.columns(2, gap="large")

    with g3:
        fig_sp = px.scatter(
            df.sample(min(len(df), 1500), random_state=42),
            x="study_hours_per_day",
            y="participation_score",
            color="grade_tier",
            category_orders={"grade_tier": tier_order},
            color_discrete_sequence=["#10b981", "#3b82f6", "#f59e0b"],
            opacity=0.72,
            title="Study Hours vs. Participation Score by Tier"
        )
        st.plotly_chart(style_fig(fig_sp, height=380), width="stretch")

    with g4:
        pe_df = df.groupby(["parent_education", "grade_tier"]).size().reset_index(name="Students")
        fig_pe = px.bar(
            pe_df, x="parent_education", y="Students", color="grade_tier",
            barmode="group", category_orders={"grade_tier": tier_order},
            color_discrete_sequence=["#10b981", "#3b82f6", "#f59e0b"],
            title="Tiers Grouped by Parent Education"
        )
        st.plotly_chart(style_fig(fig_pe, height=380), width="stretch")

with tab3:
    test_m = metrics_data.get("test_metrics", {})
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Selected Model", metrics_data.get("selected_model", "Tuned Random Forest"))
    m2.metric("5-Fold CV Macro F1", f"{metrics_data.get('cv_macro_f1', 0.0):.4f}")
    m3.metric("Test Accuracy", f"{test_m.get('accuracy', 0.0) * 100:.2f}%")
    m4.metric("Test Balanced Acc", f"{test_m.get('balanced_accuracy', 0.0) * 100:.2f}%")

    st.write("")
    st.caption(f"Best Hyperparameters (loaded from `model_metrics.json`): `{metrics_data.get('best_params', {})}`")

    fig_fi = px.bar(
        imp_df, x="Importance", y="Feature", orientation="h",
        color="Importance", color_continuous_scale="Turbo",
        title="Feature Importances Learned by Saved Pipeline"
    )
    fig_fi.update_layout(coloraxis_showscale=False)
    st.plotly_chart(style_fig(fig_fi, height=450), width="stretch")

with tab4:
    st.subheader("📈 Student Performance Insights & Evaluation Summary")

    ins1, ins2 = st.columns(2, gap="large")
    with ins1:
        t_summary = df["grade_tier"].value_counts().reindex(tier_order).dropna().reset_index()
        t_summary.columns = ["Tier", "Records"]
        t_summary["Share (%)"] = (t_summary["Records"] / len(df) * 100).round(2)

        fig_donut = px.pie(
            t_summary, names="Tier", values="Records", hole=0.48,
            color="Tier", color_discrete_sequence=["#10b981", "#3b82f6", "#f59e0b"],
            title="3-Tier Distribution Share (%)"
        )
        fig_donut.update_traces(textinfo="label+percent")
        st.plotly_chart(style_fig(fig_donut, height=370), width="stretch")

    with ins2:
        tier_avgs = (
            df.groupby("grade_tier")[["study_hours_per_day", "attendance_percentage", "participation_score", "sleep_hours"]]
            .mean()
            .reindex(tier_order)
            .dropna()
            .round(2)
            .reset_index()
        )
        tier_avgs.columns = ["Tier", "Avg Study (hrs)", "Avg Attendance (%)", "Avg Participation", "Avg Sleep (hrs)"]
        st.markdown("**Tier-Wise Student Habit Averages**")
        st.dataframe(tier_avgs, hide_index=True, width="stretch")

        st.markdown("**Model Comparison (Loaded from `model_metrics.json`)**")
        lr_m = metrics_data.get("logistic_regression_test_metrics", {})
        rf_m = metrics_data.get("test_metrics", {})
        comp_table = pd.DataFrame([
            {
                "Model": "Majority Baseline",
                "Accuracy": metrics_data.get("majority_baseline_test_accuracy"),
                "Balanced Acc": None,
                "Weighted F1": None,
                "Macro F1": None,
            },
            {
                "Model": "Logistic Regression",
                "Accuracy": lr_m.get("accuracy"),
                "Balanced Acc": lr_m.get("balanced_accuracy"),
                "Weighted F1": lr_m.get("f1_weighted"),
                "Macro F1": lr_m.get("f1_macro"),
            },
            {
                "Model": "Tuned Random Forest",
                "Accuracy": rf_m.get("accuracy"),
                "Balanced Acc": rf_m.get("balanced_accuracy"),
                "Weighted F1": rf_m.get("f1_weighted"),
                "Macro F1": rf_m.get("f1_macro"),
            },
        ])
        st.dataframe(comp_table, hide_index=True, width="stretch")

    st.markdown('<div class="glass-box">', unsafe_allow_html=True)
    st.markdown("""
    **⚠️ Key Model Limitations & Interpretation Notes**
    - **Habit-Only Signal:** Direct exam/assignment scores were removed to prevent leakage; predicting exact grades strictly from habits and background captures limited variance.
    - **5-Grade vs. 3-Tier Framing:** Splitting `A`–`F` into `High` (`A`/`B`), `Medium` (`C`), and `Low` (`D`/`F`) improves class balance over raw 5-class `A`/`F` sparsity, while results remain statistical estimates rather than guaranteed outcomes.
    """)
    st.markdown("</div>", unsafe_allow_html=True)

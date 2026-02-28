import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="CurricuForge AI",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CUSTOM STYLING ---------------- #
st.markdown("""
<style>
    .main {
        background-color: #0E1117;
    }
    h1, h2, h3 {
        color: #00F5D4;
    }
    .stMetric {
        background-color: #1E222A;
        padding: 15px;
        border-radius: 10px;
    }
    .stButton>button {
        background-color: #00F5D4;
        color: black;
        border-radius: 8px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #
st.markdown("""
# 🚀 CurricuForge AI  
### Multi-Industry Career & Workforce Intelligence Platform  
Analyze resumes. Discover career alignment. Identify skill gaps.
""")

st.markdown("---")

# ---------------- LOAD DATA ---------------- #
df = pd.read_csv("job_roles.csv")

uploaded_file = st.file_uploader("📄 Upload Your Resume (TXT format)", type=["txt"])

# ---------------- RESUME ANALYSIS ---------------- #
if uploaded_file is not None:

    resume_text = uploaded_file.read().decode("utf-8").lower()

    role_scores = []
    unique_roles = df["role"].unique()

    for role in unique_roles:
        role_data = df[df["role"] == role]
        skills = role_data["skill"].tolist()
        industry = role_data["industry"].iloc[0]

        matched_skills = []
        missing_skills = []

        for skill in skills:
            if skill.lower() in resume_text:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

        score = round((len(matched_skills) / len(skills)) * 100, 2)

        role_scores.append({
            "Role": role,
            "Industry": industry,
            "Alignment Score (%)": score,
            "Matched Skills": len(matched_skills),
            "Missing Skills": len(missing_skills)
        })

    results_df = pd.DataFrame(role_scores)
    results_df = results_df.sort_values(by="Alignment Score (%)", ascending=False)

    # ---------------- TOP MATCHES ---------------- #
    st.markdown("---")
    st.subheader("🎯 Top Career Matches Based on Your Resume")

    top_roles = results_df.head(3)

    for index, row in top_roles.iterrows():
        st.success(
            f"{row['Role']} ({row['Industry']}) — {row['Alignment Score (%)']}% Match"
        )

    # ---------------- INDUSTRY ALIGNMENT ---------------- #
    st.markdown("---")
    st.subheader("🏭 Industry Alignment Overview")

    industry_scores = results_df.groupby("Industry")["Alignment Score (%)"].mean().reset_index()
    industry_scores = industry_scores.sort_values(by="Alignment Score (%)", ascending=False)

    st.dataframe(industry_scores, use_container_width=True)

    # ---------------- FULL ROLE RANKING ---------------- #
    st.markdown("---")
    st.subheader("📊 Complete Role Compatibility Ranking")

    st.dataframe(results_df, use_container_width=True)

    # ---------------- VISUAL ANALYTICS ---------------- #
    st.markdown("---")
    st.subheader("📈 Industry Alignment Chart")

    fig, ax = plt.subplots()
    ax.bar(industry_scores["Industry"], industry_scores["Alignment Score (%)"])
    ax.set_ylabel("Average Alignment Score (%)")
    ax.set_xlabel("Industry")
    ax.set_title("Industry-Level Compatibility Overview")
    plt.xticks(rotation=45)

    st.pyplot(fig)

    # ---------------- CAREER INSIGHT ---------------- #
    st.markdown("---")
    st.subheader("💡 Career Intelligence Insight")

    best_role = top_roles.iloc[0]["Role"]
    best_industry = top_roles.iloc[0]["Industry"]
    best_score = top_roles.iloc[0]["Alignment Score (%)"]

    st.info(
        f"Based on your resume analysis, you show strongest alignment with "
        f"**{best_role}** in the **{best_industry}** industry "
        f"with a compatibility score of **{best_score}%**. "
        "Consider applying to roles in this domain or strengthening missing advanced skills to improve competitiveness."
    )

# ---------------- FOOTER ---------------- #
st.markdown("---")
st.markdown("### 🌟 Platform Capabilities")

st.markdown("""
- 🌍 Multi-Industry Career Matching (Technology, Finance, Military, Healthcare, Aviation & More)  
- 📄 Intelligent Resume Skill Scanning  
- 📊 Role & Industry Alignment Analytics  
- 🎯 Career Recommendation Engine  
- 🚀 Workforce Intelligence Dashboard  
""")
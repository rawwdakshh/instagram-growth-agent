import streamlit as st
from src.database import init_db, get_posts, get_metrics, add_post, update_post_status, delete_post, add_metric, replace_metrics
from src.analytics import summarize_metrics, build_recommendations, sample_metrics
from src.content import generate_ideas

st.set_page_config(page_title="Instagram Growth Agent", page_icon="📈", layout="wide", initial_sidebar_state="expanded")
init_db()

st.markdown("""
<style>
:root { color-scheme: dark; }
[data-testid="stAppViewContainer"] { background: #0b1020; }
[data-testid="stSidebar"] { background: #10182b; border-right: 1px solid #26334d; }
.block-container { padding-top: 1.6rem; max-width: 1500px; }
.iga-hero { padding: 1.35rem 1.5rem; border: 1px solid #263b5d; border-radius: 18px;
background: linear-gradient(120deg,#14233d,#111827 65%,#14233d); margin-bottom: 1.2rem; }
.iga-muted { color: #9aa9c2; }
.iga-card { background: #121c30; border: 1px solid #26334d; border-radius: 15px; padding: 16px; }
div[data-testid="stMetric"] { background:#121c30; border:1px solid #26334d; padding:15px; border-radius:14px; }
div.stButton > button { border-radius: 10px; }
h1,h2,h3 { letter-spacing: -0.025em; }
</style>
""", unsafe_allow_html=True)

PAGES = ["Command Center", "Account Analytics", "Growth Intelligence", "Content Strategist",
         "Audience Intelligence", "Competitor Research", "Content Planner",
         "Automation Manager", "Performance Reports", "Settings"]

with st.sidebar:
    st.markdown("## 📈 IGA")
    st.caption("INSTAGRAM GROWTH AGENT")
    page = st.radio("WORKSPACE", PAGES, label_visibility="visible")
    st.divider()
    st.markdown("**ACCOUNT**")
    st.markdown("@raww.dakshh")
    st.caption("Creator workspace")
    st.divider()
    st.caption("PHASE 1 · FOUNDATION")
    st.caption("Cloud storage upgrade planned for Phase 3")

metrics = get_metrics()
if metrics.empty:
    metrics = sample_metrics()

summary = summarize_metrics(metrics)
posts = get_posts()

def hero(title, subtitle):
    st.markdown(f'<div class="iga-hero"><h1 style="margin:0">{title}</h1><p class="iga-muted" style="margin:8px 0 0">{subtitle}</p></div>', unsafe_allow_html=True)

def metric_row(data):
    cols = st.columns(4)
    entries = [("Followers", f'{data["followers"]:,}'), ("Total reach", f'{data["reach"]:,}'),
               ("Engagement rate", f'{data["engagement_rate"]:.2f}%'), ("Content pieces", f'{data["content_count"]:,}')]
    for col, (label, value) in zip(cols, entries):
        col.metric(label, value)

if page == "Command Center":
    hero("Command Center", "Your creator growth operations, in one place.")
    st.info("DATA MODE: " + ("Imported / manually entered data" if not get_metrics().empty else "DEMO SAMPLE DATA — replace it with your own Instagram export."))
    metric_row(summary)
    left, right = st.columns([1.5, 1])
    with left:
        st.subheader("Performance snapshot")
        st.line_chart(metrics.set_index("date")[["reach", "followers"]], height=280)
    with right:
        st.subheader("Today's priorities")
        for item in build_recommendations(metrics)[:4]:
            st.markdown(f"- **{item['title']}**  \n{item['detail']}")
    st.subheader("Content pipeline")
    if posts.empty:
        st.caption("Your planner is empty. Add your first idea in Content Planner.")
    else:
        st.dataframe(posts[["publish_date", "title", "format", "status"]].head(6), use_container_width=True, hide_index=True)

elif page == "Account Analytics":
    hero("Account Analytics", "Understand what your content is doing.")
    st.info("Only data you import or enter is shown as account data. No Instagram API connection is active.")
    metric_row(summary)
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Reach over time")
        st.area_chart(metrics.set_index("date")["reach"], height=260)
    with c2:
        st.subheader("Engagement over time")
        st.line_chart(metrics.set_index("date")[["likes", "comments", "saves", "shares"]], height=260)
    st.subheader("Import daily metrics CSV")
    st.caption("Required columns: date, followers, reach, impressions, likes, comments, saves, shares. Upload replaces the current metrics dataset.")
    uploaded = st.file_uploader("Upload metrics CSV", type=["csv"], key="metrics_csv")
    if uploaded is not None and st.button("Import metrics", type="primary"):
        import pandas as pd
        try:
            df = pd.read_csv(uploaded)
            required = ["date","followers","reach","impressions","likes","comments","saves","shares"]
            missing = [x for x in required if x not in df.columns]
            if missing:
                st.error("Missing columns: " + ", ".join(missing))
            else:
                df["date"] = pd.to_datetime(df["date"]).dt.date.astype(str)
                for col in required[1:]:
                    df[col] = pd.to_numeric(df[col], errors="raise")
                replace_metrics(df[required])
                st.success(f"Imported {len(df)} daily records.")
                st.rerun()
        except Exception as exc:
            st.error(f"Could not import CSV: {exc}")
    with st.expander("View current metric records"):
        st.dataframe(metrics, use_container_width=True, hide_index=True)

elif page == "Growth Intelligence":
    hero("Growth Intelligence", "Practical recommendations backed by transparent rules.")
    recommendations = build_recommendations(metrics)
    for rec in recommendations:
        with st.container(border=True):
            st.markdown(f"**{rec['title']}**")
            st.write(rec["detail"])
            st.caption("WHY THIS: " + rec["reason"])
    st.subheader("Performance definitions")
    st.markdown("- Engagement rate = (likes + comments + saves + shares) ÷ reach × 100.\n- Follower change = latest recorded followers minus earliest recorded followers.\n- These are descriptive indicators, not predictions or guarantees.")

elif page == "Content Strategist":
    hero("Content Strategist", "Generate practical content directions for your creator audience.")
    st.caption("Starter context: AI tools, hidden websites, editing resources, creator productivity and content creation.")
    col1, col2 = st.columns(2)
    with col1:
        pillar = st.selectbox("Content pillar", ["All pillars","AI tools & discoveries","Editing skills","Hidden websites & free resources","Content creation & growth","Creator productivity"])
    with col2:
        fmt = st.selectbox("Preferred format", ["Reel","Carousel","Either"])
    ideas = generate_ideas(pillar, fmt)
    for idea in ideas:
        with st.container(border=True):
            st.markdown(f"### {idea['title']}")
            st.markdown(f"**Hook:** {idea['hook']}")
            st.write(idea["angle"])
            st.caption(f"Format: {idea['format']} · SEO: {idea['keywords']} · Hashtags: {idea['hashtags']}")
            if st.button("Add to planner", key="idea_"+idea["id"]):
                add_post(idea["title"], idea["format"], idea["hook"], idea["angle"], idea["keywords"], idea["hashtags"], "Idea", "")
                st.success("Added to Content Planner.")

elif page == "Audience Intelligence":
    hero("Audience Intelligence", "Audience insights workspace.")
    st.warning("Audience demographics and active-time insights are not connected in Phase 1.")
    st.write("Once eligible official Meta insights are configured, this module can analyze available age ranges, gender distribution, locations and audience activity.")
    st.markdown("**Current safe inputs**")
    st.markdown("- Your own manually supplied audience observations.\n- Aggregated, permitted insights you export from Meta.\n- Engagement patterns from your imported post-level results.")
    notes = st.text_area("Audience observations", placeholder="Example: beginner editors respond to short practical tutorials.")
    if st.button("Save audience notes"):
        st.session_state["audience_notes"] = notes
        st.success("Notes saved for this active session. Persistent notes arrive with Phase 3.")

elif page == "Competitor Research":
    hero("Competitor Research", "Track public content patterns without scraping or bypassing restrictions.")
    st.warning("Phase 1 provides a manual research register only. No Instagram scraping or automated competitor collection is implemented.")
    handles = st.text_area("Competitor handles (one per line)", placeholder="@creator_one\n@creator_two")
    observations = st.text_area("Public observations", placeholder="Recurring topics, visible formats, public posting patterns...")
    if st.button("Save research notes"):
        st.session_state["competitor_handles"] = handles
        st.session_state["competitor_observations"] = observations
        st.success("Research notes saved for this active session.")
    st.caption("Only use public information and methods permitted by Meta and applicable law.")

elif page == "Content Planner":
    hero("Content Planner", "Turn ideas into an intentional publishing pipeline.")
    with st.expander("＋ Create content item", expanded=True):
        with st.form("new_post"):
            title = st.text_input("Working title", placeholder="e.g. 3 free AI tools for faster editing")
            fmt = st.selectbox("Format", ["Reel","Carousel","Story","Post"])
            hook = st.text_area("Hook")
            caption = st.text_area("Caption / outline")
            keywords = st.text_input("SEO keywords")
            hashtags = st.text_input("Hashtags")
            date = st.date_input("Planned date")
            submitted = st.form_submit_button("Add to planner", type="primary")
            if submitted:
                if not title.strip():
                    st.error("Add a working title first.")
                else:
                    add_post(title, fmt, hook, caption, keywords, hashtags, "Idea", str(date))
                    st.success("Content item created.")
                    st.rerun()
    posts = get_posts()
    st.subheader("Content pipeline")
    if posts.empty:
        st.info("No content yet. Create an item above or send an idea from Content Strategist.")
    else:
        for _, p in posts.iterrows():
            with st.container(border=True):
                a, b = st.columns([3,1])
                with a:
                    st.markdown(f"**{p['title']}** · {p['format']}")
                    st.caption(f"Planned: {p['publish_date'] or 'Not set'} · Status: {p['status']}")
                    if p["hook"]: st.write("Hook: " + p["hook"])
                with b:
                    new_status = st.selectbox("Status", ["Idea","Drafting","Ready for approval","Approved","Published"], index=["Idea","Drafting","Ready for approval","Approved","Published"].index(p["status"]), key=f"status_{p['id']}")
                    if st.button("Update", key=f"upd_{p['id']}"):
                        update_post_status(int(p["id"]), new_status); st.rerun()
                    if st.button("Delete", key=f"del_{p['id']}"):
                        delete_post(int(p["id"])); st.rerun()
    st.caption("Approved is a planning status only. Nothing is published automatically.")

elif page == "Automation Manager":
    hero("Automation Manager", "Human approval stays in control.")
    st.info("Phase 1 does not run background jobs or publish content. This workspace documents the manual approval flow.")
    st.markdown("1. Create idea → 2. Draft content → 3. Mark Ready for approval → 4. Review → 5. Mark Approved → 6. Publish manually in Instagram.")
    st.error("No automatic publishing is enabled.")

elif page == "Performance Reports":
    hero("Performance Reports", "A readable snapshot of the data you have supplied.")
    metric_row(summary)
    st.subheader("Daily records")
    st.dataframe(metrics, use_container_width=True, hide_index=True)
    st.download_button("Download metrics CSV", metrics.to_csv(index=False).encode("utf-8"), "instagram_metrics.csv", "text/csv")

elif page == "Settings":
    hero("Settings", "Workspace configuration and data controls.")
    st.markdown("**Instagram account:** @raww.dakshh")
    st.markdown("**Account type:** Creator")
    st.markdown("**Data source:** " + ("Imported/manual" if not get_metrics().empty else "Sample dataset"))
    st.markdown("**Storage:** SQLite on host filesystem — temporary on Community Cloud.")
    st.warning("Do not use Phase 1 cloud SQLite as your only copy of important data. Phase 3 will add persistent storage.")
    if st.button("Reset metrics to sample data"):
        replace_metrics(sample_metrics()); st.success("Metrics reset to sample dataset."); st.rerun()
    st.caption("No Instagram password or access token is requested by this application.")

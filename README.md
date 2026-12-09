# Instagram Growth Agent — Phase 1

A cloud-deployable Streamlit foundation for `@raww.dakshh`. Built with Python, Pandas, NumPy, Plotly and SQLite. No paid AI APIs, no Instagram password collection, and no automatic publishing.

## Phase 1 features

- Dark responsive Streamlit dashboard with ten workspace sections.
- Clearly labelled sample analytics; CSV import for daily account metrics.
- Engagement-rate calculation and explainable rule-based recommendations.
- Starter content idea generator for AI tools, editing, useful websites, creator growth and productivity.
- SQLite content planner with create, status-update and delete operations.
- Manual approval workflow; publishing is not implemented.

## Important data and hosting limitations

Streamlit Community Cloud is free and connects to GitHub, but apps can hibernate after inactivity. The app's local SQLite file is not durable cloud storage and may be lost when the app is restarted or redeployed. Do not treat it as a permanent database or store irreplaceable records in Phase 1. Phase 3 is intended to replace this with persistent cloud storage.

Sample analytics are synthetic demonstration data, not actual Instagram account performance. Imported CSV data is shown as user-supplied data. There is no live Meta API connection in this phase.

## Deploy to Streamlit Community Cloud

1. Push the contents of this project folder to your existing GitHub repository `instagram-growth-agent`.
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Select **Create app** and choose your existing repository.
4. Set branch to `main` (or your actual default branch).
5. Set **Main file path** to `app.py`.
6. Deploy. Streamlit installs packages from `requirements.txt`.
7. Open the generated app URL and verify the Command Center.

The GitHub repository must be accessible to Streamlit. Private repository access requires authorizing it in Streamlit's linked-account settings. You need repository admin permission to deploy.

## Run locally (optional)

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

## CSV format

Required headers:

```csv
date,followers,reach,impressions,likes,comments,saves,shares
2026-12-01,125,900,1200,65,8,14,9
```

Each row represents one day. Numeric columns must contain whole-number values. Importing a CSV replaces the current metrics table.

## Project layout

```text
instagram-growth-agent/
├── app.py
├── src/
│   ├── __init__.py
│   ├── analytics.py
│   ├── content.py
│   └── database.py
├── .streamlit/config.toml
├── tests/test_core.py
├── requirements.txt
├── runtime.txt
├── .gitignore
└── README.md
```

## Security and platform boundaries

- Never enter an Instagram password into this application.
- Do not commit access tokens, `.env` files or Streamlit secrets.
- Competitor workspace is manual research notes only; no scraping is implemented.
- Publishing is manual. "Approved" is a planning status, not a publish command.
- Meta API integration requires a separately configured eligible professional account, Meta app, permissions and review where applicable.

## Testing

Run:

```bash
python -m unittest discover -s tests -v
```

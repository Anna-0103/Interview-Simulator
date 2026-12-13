# Deploy the website on Streamlit Community Cloud

The Streamlit interface reuses `advance` and Gemini calls from `server.py`.
Each visitor's interview is kept in Streamlit session state. The original
two-question sequence, final feedback, and transcript download are preserved.
Refreshing or disconnecting can reset a session; transcripts are not saved to disk.

## Website repository files

Keep these paths relative to the repository root:

```text
streamlit_app.py
requirements.txt
.gitignore
server.py
knowledge/
  concepts.md
  sources.md
  transcripts/
    anthropic-public-course.md
```

Upload the current `server.py`, not an older copy from before the Gemini fixes.
Its original HTTP server starts only when run directly; importing it from
Streamlit does not start a second server. `web/index.html` can stay in the
repository for the original interface but is not used by Streamlit.

The other 25 full video transcripts and the local agent files are not needed to
execute this website. The source index can reference files in the local project;
those references are provenance information, not runtime file reads.

## Deployment

1. Connect the website GitHub repository to Streamlit Community Cloud.
2. Select the branch and `streamlit_app.py` as the main file.
3. In Advanced settings, choose Python 3.12 and enter these secrets, replacing
   the placeholder only in Streamlit's secret settings:

```toml
GEMINI_API_KEY = "your-actual-gemini-api-key"
GEMINI_MODEL = "gemini-3.5-flash-lite"
```

4. Deploy. Do not configure HOST, PORT, or `python server.py` as a start command
   for this Streamlit deployment. Streamlit runs the selected entry point.
5. Test question 1, question 2, final feedback, and the transcript download. Test
   a second browser session to confirm its conversation starts independently.

Never commit a real key. If a key has already been published, removing it from
the latest commit is insufficient: revoke that key and configure a replacement.

For local Streamlit use, install requirements and run:

```powershell
py -m pip install -r requirements.txt
$env:GEMINI_API_KEY = 'your-actual-gemini-api-key'
py -m streamlit run streamlit_app.py
```

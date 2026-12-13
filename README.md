# AI Job Interview Simulator

Two implementations for the assignment: an API-connected website and a local
agent project using AGENTS.md and SKILL.md. Requires Python 3.10+ for the website;
no third-party Python packages are needed.

## Start the website (PowerShell)

```powershell
$env:GEMINI_API_KEY = 'your-gemini-api-key'
$env:GEMINI_MODEL = 'gemini-3.5-flash-lite'
python server.py
```

Open http://localhost:8000. Complete two questions and download the transcript.
The key stays on the server. API calls may incur provider charges. Optionally
set GEMINI_MODEL to another Gemini model available to your key. Requests use
Google's native Gemini generateContent API.
No credentials are bundled. Never commit your key.

## Start the local project interview

Open this directory in a local agent environment that reads root AGENTS.md
(such as Codex). Send: `Start an interview`. The root instructions direct the
agent to skills/interview/SKILL.md. This uses the agent's configured model;
it does not imply the model itself runs offline. If your environment needs
explicit skill registration, register that file or ask it to follow the file.

## Validate

```powershell
python -m unittest discover -s tests -v
```

Tests mock the provider and check turn order, early completion rejection, and
failure recovery. A real provider smoke test still requires credentials.

## Before submission

1. Review knowledge/sources.md for coverage of all 26 assigned sources. There are
   25 unchanged user-supplied video transcripts plus public Anthropic course
   reading notes with source links. Some interactive content and embedded video
   transcripts were unavailable. File presence is not independent audio verification.
2. Practise both versions. Check timing, question difficulty, and corrections.
3. Save one actual complete interview from each version.
4. Publish the project repository without credentials or restricted materials.
5. Deploy the website to a Python host, configure the API key as a secret, and
   set HOST=0.0.0.0 and PORT as required by the host. This starter is intended for
   local practice. Before exposing it publicly add HTTPS, access control, request
   rate limits, and production hosting. Sessions are held in memory and disappear
   on restart; model requests are serialized and there is a 500-session cap.
6. Submit the website URL, repository URL, and both transcripts.

Answers are sent to the configured model provider. The app writes no answers to
disk; downloads are initiated by the candidate. Keep sensitive business data out
of practice answers.

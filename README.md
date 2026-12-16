# Santa's Christmas World Tour

A ten-question city-finding quiz for ages 10–14. Students read a general-knowledge clue, zoom the world map, and click near the correct city. Santa moves to each correct destination. Choose between two levels: Level 1 shows possible destinations as map dots, while Level 2 hides all destination markers.

## Deploy with GitHub + Streamlit Community Cloud

1. Sign in or create an account at https://github.com/.
2. Create a new repository, for example `santas-world-tour`.
3. Upload `app.py` and `requirements.txt` to the repository.
4. Go to https://share.streamlit.io/ and sign in with GitHub.
5. Choose **Create app**, select your repository and branch, and set the main file path to `app.py`.
6. Click **Deploy**. Streamlit installs the packages from `requirements.txt`.
7. Copy the Streamlit URL and share it with students.

No database, API keys, or secrets are needed for this single-player version.

## How it works
- Each student plays independently in their browser session.
- Level 1 shows ten small, unlabelled dots for the possible destination cities; Level 2 has no destination markers.
- Students zoom in and click on the map.
- A click within 350 km of the correct city counts as correct.
- Correct destinations appear in Santa's stop list and route.

## Editing questions
Edit the `QUESTIONS` list in `app.py`. Each question needs `question`, `city`, `country`, `lat`, `lon`, and `fact`. Use decimal coordinates for the city centre.

## Note
The quiz records map clicks only; it does not track participants' real-world locations.

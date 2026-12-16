import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class LevelPersistenceTest(unittest.TestCase):
    def test_level_two_persists_after_first_question(self):
        app_path = Path(__file__).parents[1] / "app.py"
        app = AppTest.from_file(str(app_path)).run()
        app.selectbox[0].set_value("Level 2 — No destination markers").run()

        app.session_state["q"] = 1
        app.session_state["stops"] = [
            {"city": "Paris", "country": "France", "lat": 48.8566, "lon": 2.3522}
        ]
        app.run()

        self.assertEqual(
            app.session_state.get("level"), "Level 2 — No destination markers"
        )


if __name__ == "__main__":
    unittest.main()
import json
import os
import tempfile
import unittest
from io import BytesIO
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import main


ID = json.loads((Path(__file__).resolve().parents[1] / "_data" / "scholar.json").read_text())["scholar_id"]


def profile(value="1,234", user=ID):
    return f"""
    <link rel="canonical" href="https://scholar.google.com/citations?user={user}&amp;hl=en">
    <table id="gsc_rsb_st">
      <thead><tr><th></th><th>All</th><th>Since 2021</th></tr></thead>
      <tbody>
        <tr><td><a>Citations</a></td><td>{value}</td><td>123</td></tr>
        <tr><td>h-index</td><td>10</td><td>8</td></tr>
      </tbody>
    </table>
    <tr class="gsc_a_tr"><td class="gsc_a_c"></td></tr>
    """.encode()


class ScholarTest(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ, SYNC_SNAPSHOT="false", MANUAL_CITATIONS="")
        env.start()
        self.addCleanup(env.stop)

    def test_manual_confirmation_never_calls_scholar(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict(
            os.environ, SCHOLAR_OUTPUT=folder, MANUAL_CITATIONS=" 377 ", GITHUB_ACTIONS="false"
        ), patch.object(main, "urlopen") as get, patch("builtins.print"):
            main.main()
            path = Path(folder, "gs_data.json")
            data = json.loads(path.read_text())
            self.assertEqual((data["scholar_id"], data["source"], data["citedby"]), (ID, "manual", 377))
            self.assertEqual(json.loads(Path(folder, "gs_data_shieldsio.json").read_text())["message"], "377")
            for value in ["0", "-10", "3.77", "377次", "1000000000", "1\n2", "3,770"]:
                os.environ["MANUAL_CITATIONS"] = value
                with self.assertRaisesRegex(SystemExit, "positive integer"):
                    main.main()
                self.assertEqual(json.loads(path.read_text()), data)
            get.assert_not_called()

    def test_snapshot_does_not_change_the_confirmation_time(self):
        previous = {"scholar_id": ID, "citedby": 377, "updated": "2026-12-25T04:55:38+00:00", "source": "manual"}
        with patch.dict(os.environ, SYNC_SNAPSHOT="true"), patch.object(main, "urlopen") as get:
            self.assertEqual(main.get_total(previous), previous)
            get.assert_not_called()

    def test_total_does_not_need_full_paper_list(self):
        data = main.parse_profile(profile(), ID)
        self.assertEqual(data["citedby"], 1234)
        self.assertEqual(data["scholar_id"], ID)
        self.assertNotIn("publications", data)

    def test_reject_wrong_profile_missing_fields_and_challenges(self):
        for source in [b"<html>Verify you are human</html>", profile(user="other"),
                       profile(""), profile("-2"), profile("4,1"),
                       profile().replace(b"All", b"Since 2019"),
                       profile().replace(b"Citations", b"h-index")]:
            with self.subTest(source=source), self.assertRaises(ValueError):
                main.parse_profile(source, ID)

    def test_action_diagnostics_do_not_expose_response_data(self):
        with tempfile.TemporaryDirectory() as folder:
            summary = Path(folder, "summary.md")
            cases = [
                (HTTPError("https://scholar.google.com", 429, "private", {}, None), "HTTP 429"),
                (TimeoutError("private"), "timed out"),
                (BytesIO(b"<html>private</html>"), "verifiable profile"),
            ]
            for response, reason in cases:
                with self.subTest(reason=reason), patch.dict(
                    os.environ, GITHUB_ACTIONS="true", GITHUB_STEP_SUMMARY=str(summary),
                    GOOGLE_SCHOLAR_ID=ID, SCHOLAR_OUTPUT=folder
                ), patch.object(main, "urlopen", side_effect=[response]) as get, patch("builtins.print") as log:
                    with self.assertRaisesRegex(SystemExit, reason):
                        main.main()
                    get.assert_called_once()
                    message = log.call_args.args[0]
                    self.assertTrue(message.startswith("::error title=Google Scholar::"))
                    for text in [message, summary.read_text()]:
                        self.assertIn(reason, text)
                        self.assertNotIn("private", text)
                    self.assertFalse(Path(folder, "gs_data.json").exists())

    def test_publish_and_preserve_verified_result(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict(
            os.environ, SCHOLAR_OUTPUT=folder, GOOGLE_SCHOLAR_ID=ID, GITHUB_ACTIONS="false"
        ), patch.object(main, "urlopen") as get:
            get.return_value = BytesIO(profile())
            with patch("builtins.print"):
                main.main()
            get.assert_called_once()
            self.assertEqual(get.call_args.args[0].full_url,
                             f"https://scholar.google.com/citations?user={ID}&hl=en")
            files = [Path(folder, "gs_data.json"), Path(folder, "gs_data_shieldsio.json")]
            before = [f.read_bytes() for f in files]
            self.assertEqual(json.loads(before[0])["citedby"], 1234)
            self.assertEqual(json.loads(before[1])["message"], "1234")
            get.side_effect = HTTPError("https://scholar.google.com", 429, "", {}, None)
            with self.assertRaisesRegex(SystemExit, "HTTP 429"):
                main.main()
            get.side_effect = None
            get.return_value = BytesIO(profile("0"))
            with self.assertRaisesRegex(SystemExit, "zero"):
                main.main()
            get.return_value = BytesIO(b"<html>Sign in</html>")
            with self.assertRaisesRegex(SystemExit, "verifiable profile"):
                main.main()
            self.assertEqual(before, [f.read_bytes() for f in files])


if __name__ == "__main__":
    unittest.main()

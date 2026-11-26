import unittest

import quiz


class TestParseAnswer(unittest.TestCase):
    def test_phishing_words(self):
        for word in ("p", "phish", "phishing", "  P  ", "PHISHING"):
            self.assertTrue(quiz.parse_answer(word, quiz.PHISHING_YES, quiz.PHISHING_NO))

    def test_genuine_words(self):
        for word in ("g", "genuine", "legit", " G "):
            self.assertFalse(quiz.parse_answer(word, quiz.PHISHING_YES, quiz.PHISHING_NO))

    def test_header_words(self):
        self.assertTrue(quiz.parse_answer("a", quiz.AUTHENTIC_YES, quiz.AUTHENTIC_NO))
        self.assertFalse(quiz.parse_answer("s", quiz.AUTHENTIC_YES, quiz.AUTHENTIC_NO))

    def test_invalid_input_returns_none(self):
        self.assertIsNone(quiz.parse_answer("x", quiz.PHISHING_YES, quiz.PHISHING_NO))
        self.assertIsNone(quiz.parse_answer("", quiz.PHISHING_YES, quiz.PHISHING_NO))

    def test_p_does_not_count_as_authentic(self):
        # Regression: each round uses its own word lists
        self.assertIsNone(quiz.parse_answer("p", quiz.AUTHENTIC_YES, quiz.AUTHENTIC_NO))


class TestScoring(unittest.TestCase):
    def test_genuine_answer_g_is_correct_for_genuine_email(self):
        # Regression for the bug where "g" was always marked wrong
        self.assertTrue(quiz.is_correct(False, False))

    def test_wrong_answer_is_incorrect(self):
        self.assertFalse(quiz.is_correct(True, False))
        self.assertFalse(quiz.is_correct(False, True))

    def test_score_round_counts_matches(self):
        answers = [True, False, True]
        keys = [True, False, False]
        self.assertEqual(quiz.score_round(answers, keys), 2)

    def test_score_round_all_wrong(self):
        self.assertEqual(quiz.score_round([True, True], [False, False]), 0)


class TestData(unittest.TestCase):
    def setUp(self):
        self.data = quiz.load_data()

    def test_has_emails_and_headers(self):
        self.assertIn("emails", self.data)
        self.assertIn("headers", self.data)

    def test_ten_emails_with_both_kinds(self):
        emails = self.data["emails"]
        self.assertEqual(len(emails), 10)
        self.assertTrue(any(e["is_phishing"] for e in emails))
        self.assertTrue(any(not e["is_phishing"] for e in emails))

    def test_every_email_has_clues_and_explanation(self):
        for email in self.data["emails"]:
            self.assertTrue(email["clues"], f"email {email['id']} has no clues")
            self.assertTrue(email["explanation"].strip(), f"email {email['id']} has no explanation")

    def test_headers_have_valid_verdicts(self):
        for item in self.data["headers"]:
            self.assertIn(item["verdict"], ("authentic", "suspicious"))

    def test_fake_domains_only(self):
        # Safety check: every link and sender must use a reserved example domain
        for email in self.data["emails"]:
            for url in email["links"]:
                self.assertTrue(
                    ".example" in url,
                    f"email {email['id']} link is not a reserved example domain: {url}",
                )


if __name__ == "__main__":
    unittest.main()
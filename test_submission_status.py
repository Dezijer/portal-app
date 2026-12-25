"""Submission labels from the portal, tested without a login."""
import unittest

from core.extractor import OdoCustExtractor
from core.models import SubmissionStatus


class SubmissionStatusTests(unittest.TestCase):
    def setUp(self):
        self.extractor = OdoCustExtractor("https://example.invalid")

    def test_negative_labels_do_not_count_as_submitted(self):
        for label in ("Not Submitted", "Unsubmitted", "  nOt  \t SUBMITTED  ", "UNSUBMITTED"):
            with self.subTest(label=label):
                self.assertEqual(
                    self.extractor._parse_submission_status(label),
                    SubmissionStatus.NOT_SUBMITTED,
                )

    def test_other_statuses_keep_their_meaning(self):
        cases = {
            "Submitted": SubmissionStatus.SUBMITTED,
            "Submitted late": SubmissionStatus.LATE_SUBMITTED,
            "Submitted (pending review)": SubmissionStatus.SUBMITTED,
            "Graded": SubmissionStatus.GRADED,
            "Pending": SubmissionStatus.NOT_SUBMITTED,
        }
        for label, expected in cases.items():
            with self.subTest(label=label):
                self.assertEqual(self.extractor._parse_submission_status(label), expected)

"""Test reminder configuration without a portal login or outgoing messages."""
import unittest
from datetime import datetime, timedelta
from unittest.mock import Mock, patch

import config
from core.models import AcademicActivity, ActivityType, SubmissionStatus
from engine.monitor import AcademicMonitorAgent


class ReminderConfigTests(unittest.TestCase):
    def setUp(self):
        self.task = AcademicActivity(
            activity_id="demo", course_id="demo", course_name="Example",
            activity_type=ActivityType.ASSIGNMENT, title="Example task",
            deadline=datetime.now() + timedelta(hours=5),
            submission_status=SubmissionStatus.NOT_SUBMITTED,
        )
        self.db = Mock()
        self.db.get_all_activities.return_value = [self.task]

    def engine_for(self, hours):
        with patch.object(config, "REMINDER_HOURS", hours), \
             patch("engine.monitor.DocumentDownloader"), \
             patch("engine.monitor.AcademicAIAgent"):
            return AcademicMonitorAgent(Mock(), self.db, Mock(), Mock()).deadline_engine

    def test_custom_schedule_suppresses_default_and_fires_once(self):
        engine = self.engine_for([2])
        self.assertEqual(engine.evaluate_reminders(), [])
        self.task.deadline = datetime.now() + timedelta(minutes=90)
        self.assertEqual(engine.evaluate_reminders(), [(self.task, 2)])
        self.task.reminders_sent.append(2)
        self.assertEqual(engine.evaluate_reminders(), [])

    def test_default_schedule_still_uses_six_hour_window(self):
        engine = self.engine_for([72, 48, 24, 12, 6, 3, 1])
        self.assertEqual(engine.evaluate_reminders(), [(self.task, 6)])

    def test_nearest_custom_threshold_wins_and_submitted_tasks_are_skipped(self):
        engine = self.engine_for([8, 3, 10])
        self.assertEqual(engine.evaluate_reminders(), [(self.task, 8)])
        self.task.submission_status = SubmissionStatus.SUBMITTED
        self.assertEqual(engine.evaluate_reminders(), [])

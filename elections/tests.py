# elections/tests.py
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Election, Candidate, Vote
from django.db import IntegrityError
from django.utils import timezone
import datetime


class ElectionModelTest(TestCase):
    def test_create_election(self):
        user = User.objects.create_user(username="admin", password="test123")
        election = Election.objects.create(
            title="Presidential 2025",
            description="General Elections for 2025",
            created_by=user,
            start_date=timezone.now(),
            end_date=timezone.now() + datetime.timedelta(days=7)
        )
        self.assertEqual(election.title, "Presidential 2025")
        self.assertEqual(str(election), "Presidential 2025")


class CandidateModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="creator", password="test123")
        self.election = Election.objects.create(
            title="Senate Elections",
            description="Election for senate seat",
            created_by=self.user,
            start_date=timezone.now(),
            end_date=timezone.now() + datetime.timedelta(days=5)
        )

    def test_create_candidate(self):
        candidate = Candidate.objects.create(
            election=self.election,
            name="Alice Johnson",
            bio="Experienced politician"
        )
        self.assertEqual(candidate.name, "Alice Johnson")
        self.assertEqual(candidate.election.title, "Senate Elections")
        self.assertEqual(str(candidate), "Alice Johnson (Senate Elections)")


class VoteModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="voter1", password="test123")
        self.creator = User.objects.create_user(
            username="creator", password="test123")
        self.election = Election.objects.create(
            title="Governor Elections",
            description="State Governor Seat",
            created_by=self.creator,
            start_date=timezone.now(),
            end_date=timezone.now() + datetime.timedelta(days=3)
        )
        self.candidate = Candidate.objects.create(
            election=self.election,
            name="Bob Williams",
            bio="Running for governor"
        )

    def test_vote_once(self):
        # First vote should succeed
        vote = Vote.objects.create(
            election=self.election, candidate=self.candidate, voter=self.user
        )
        self.assertEqual(Vote.objects.count(), 1)
        self.assertEqual(
            str(vote),
            "voter1 voted for Bob Williams in Governor Elections"
        )

    def test_vote_twice_raises_error(self):
        Vote.objects.create(election=self.election,
                            candidate=self.candidate, voter=self.user)
        with self.assertRaises(IntegrityError):  # constraint check
            Vote.objects.create(election=self.election,
                                candidate=self.candidate, voter=self.user)

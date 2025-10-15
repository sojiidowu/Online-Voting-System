# elections/forms.py
from django import forms
from .models import Election, Candidate, Vote


class ElectionForm(forms.ModelForm):
    class Meta:
        model = Election
        fields = ['title', 'description', 'start_date', 'end_date']


class CandidateForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['name', 'bio']


class VoteForm(forms.ModelForm):
    class Meta:
        model = Vote
        fields = ['candidate']

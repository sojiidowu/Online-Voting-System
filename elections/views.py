from django.shortcuts import render, redirect, get_object_or_404
from .models import Election, Candidate, Vote
from .forms import ElectionForm, CandidateForm, VoteForm
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Count

# Create your views here.


@login_required
@permission_required('elections.add_election', raise_exception=True)
def create_election(request):
    if request.method == 'POST':
        form = ElectionForm(request.POST)
        if form.is_valid():
            election = form.save(commit=False)
            election.created_by = request.user
            election.save()
            messages.success(request, "Election created successfully!")
            return redirect('election_detail', election.id)
    else:
        form = ElectionForm()
    return render(request, 'elections/create_election.html', {'form': form})


def election_list(request):
    elections = Election.objects.all()
    return render(request, 'elections/election_list.html', {'elections': elections})


@login_required
@permission_required('elections.add_candidate', raise_exception=True)
def add_candidate(request, election_id):
    election = get_object_or_404(Election, id=election_id)

    if request.method == 'POST':
        form = CandidateForm(request.POST)
        if form.is_valid():
            candidate = form.save(commit=False)
            candidate.election = election
            candidate.save()
            messages.success(request, "Candidate added.")
            return redirect('election_detail', election.id)
    else:
        form = CandidateForm()
    return render(request, 'elections/add_candidate.html', {'form': form, 'election': election})


@login_required
def election_detail(request, election_id):
    election = get_object_or_404(Election, id=election_id)
    candidates = election.candidates.all()
    user_voted = Vote.objects.filter(
        election=election, voter=request.user).exists()
    return render(request, 'elections/election_detail.html', {
        'election': election,
        'candidates': candidates,
        'user_voted': user_voted
    })


@login_required
def vote(request, election_id):
    election = get_object_or_404(Election, id=election_id)

    # checking if election is currently opened
    if timezone.now() < election.start_date:
        messages.error(request, "Voting has not started yet.")
        return redirect('election_detail', election_id=election.id)
    if timezone.now() > election.end_date:
        messages.error(request, "Voting has ended.")
        return redirect('election_detail', election_id=election.id)

    # Prevent multiple votes by the same user
    if Vote.objects.filter(election=election, voter=request.user).exists():
        messages.warning(request, "You already voted in this election.")
        return redirect('election_detail', election_id=election.id)

    if request.method == 'POST':
        form = VoteForm(request.POST)
        form.fields['candidate'].queryset = Candidate.objects.filter(
            election=election)
        if form.is_valid():
            vote = form.save(commit=False)
            if vote.candidate.election != election:
                messages.error(request, "Invalid candidate for this election.")
                return redirect('vote', election_id=election.id)
            vote.election = election
            vote.voter = request.user
            vote.save()
            messages.success(request, "Your vote has been cast.")
            return redirect('election_detail', election_id=election.id)
    else:
        form = VoteForm()
        form.fields['candidate'].queryset = Candidate.objects.filter(
            election=election)
    return render(request, 'elections/vote.html', {
        'election': election,
        'form': form
    })


@login_required
def election_results(request, election_id):
    election = get_object_or_404(Election, id=election_id)
    results = Candidate.objects.filter(
        election=election).annotate(vote_count=Count('votes')).order_by('-vote_count')

    total_votes = sum(c .vote_count for c in results)

    # percentage for each candidate
    for c in results:
        c.percentage = (c.vote_count / total_votes *
                        100) if total_votes > 0 else 0

    context = {
        'election': election,
        'results': results,
        'total_votes': total_votes,
    }
    return render(request, 'elections/election_results.html', context)

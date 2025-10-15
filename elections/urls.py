from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_election, name='create_election'),
    path('<int:election_id>/add_candidate/',
         views.add_candidate, name='add_candidate'),
    path('<int:election_id>/', views.election_detail, name='election_detail'),
    path('<int:election_id>/vote/', views.vote, name='vote'),
    path('<int:election_id>/results/',
         views.election_results, name='election_results'),
    path('elections/', views.election_list, name='election_list'),
]

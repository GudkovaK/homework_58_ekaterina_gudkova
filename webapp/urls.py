from django.urls import path
from webapp.views import IssueListView, IssueDetailView, IssueCreateView, IssueUpdateView, IssueDeleteView

urlpatterns = [
    path('', IssueListView.as_view(), name='issue_list'),
    path('issues/<int:pk>/', IssueDetailView.as_view(), name='issue_detail'),
    path('issues/add/', IssueCreateView.as_view(), name='issue_add'),
    path('issues/<int:pk>/edit/', IssueUpdateView.as_view(), name='issue_edit'),
    path('issues/<int:pk>/delete/', IssueDeleteView.as_view(), name='issue_delete'),
]
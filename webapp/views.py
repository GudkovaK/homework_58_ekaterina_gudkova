from django.views.generic import DetailView, UpdateView, DeleteView
from webapp.models import Issue
from webapp.forms import IssueForm
from django.urls import reverse_lazy, reverse
from django.contrib.auth.mixins import LoginRequiredMixin

class IssueDetailView(DetailView):
    model = Issue
    template_name = 'webapp/issue_detail.html'
    context_object_name = 'issue'

class IssueUpdateView(LoginRequiredMixin,UpdateView):
    model = Issue
    form_class = IssueForm
    template_name = 'webapp/issue_edit.html'

    def get_success_url(self):
        return reverse('issue_detail', kwargs={'pk': self.object.pk})

class IssueDeleteView(LoginRequiredMixin,DeleteView):
    model = Issue
    template_name = 'webapp/issue_delete.html'
    
    def get_success_url(self):
        return reverse('project_detail', kwargs={'pk': self.object.project.pk})

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import TemplateView
from webapp.models import Issue
from webapp.forms import IssueForm

class IssueListView(TemplateView):
    template_name = 'webapp/issue_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['issues'] = issue.objects.all().order_by('-created_at')
        return context

class IssueDetailView(TemplateView):
    template_name = 'webapp/issue_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['issue'] = get_object_or_404(Issue, pk=kwargs['pk'])
        return context

class IssueCreateView(View):
    def get(self, request):
        form = IssueForm()
        return render(request, 'webapp/issue_create.html', {'form': form})

    def post(self, request):
        form = IssueForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('issue_list')
        return render(request, 'webapp/issue_create.html', {'form': form})

class IssueUpdateView(View):
    def get(self, request, pk):
        issue = get_object_or_404(Issue, pk=pk)
        form = IssueForm(instance=issue)
        return render(request, 'webapp/issue_edit.html', {'form': form, 'issue': issue})

    def post(self, request, pk):
        issue = get_object_or_404(Issue, pk=pk)
        form = IssueForm(request.POST, instance=issue)
        if form.is_valid():
            form.save()
            return redirect('issue_detail', pk=issue.pk)
        return render(request, 'webapp/issue_edit.html', {'form': form, 'issue': issue})

class IssueDeleteView(View):
    def get(self, request, pk):
        issue = get_object_or_404(Issue, pk=pk)
        return render(request, 'webapp/issue_delete.html', {'issue': issue})

    def post(self, request, pk):
        issue = get_object_or_404(Issue, pk=pk)
        issue.delete()
        return redirect('issue_list')
# Create your views here.

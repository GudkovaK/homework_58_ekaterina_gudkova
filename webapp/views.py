from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import TemplateView, FormView
from webapp.models import Issue
from webapp.forms import IssueForm
from django.urls import reverse

class IssueListView(TemplateView):
    template_name = 'webapp/issue_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['issues'] = Issue.objects.all().order_by('-created_at')
        return context

class IssueDetailView(TemplateView):
    template_name = 'webapp/issue_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['issue'] = get_object_or_404(Issue, pk=kwargs['pk'])
        return context

class IssueCreateView(FormView):
    template_name = 'webapp/issue_create.html'
    form_class = IssueForm

    def form_valid(self, form):
        self.issue = form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('issue_detail', kwargs={'pk': self.issue.pk})

class IssueUpdateView(FormView):
    template_name = 'webapp/issue_edit.html'
    form_class = IssueForm

    def dispatch(self, request, *args, **kwargs):
        self.issue = get_object_or_404(Issue, pk=kwargs['pk'])
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['issue'] = self.issue
        return context

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['instance'] = self.issue
        return kwargs

    def form_valid(self, form):
        self.issue = form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('issue_detail', kwargs={'pk': self.issue.pk})


class IssueDeleteView(View):
    def get(self, request, pk):
        issue = get_object_or_404(Issue, pk=pk)
        from django.shortcuts import render
        return render(request, 'webapp/issue_delete.html', {'issue': issue})

    def post(self, request, pk):
        issue = get_object_or_404(Issue, pk=pk)
        issue.delete()
        from django.shortcuts import redirect
        return redirect('issue_list')
# Create your views here.

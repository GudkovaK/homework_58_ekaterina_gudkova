from django import forms
from webapp.models import Status, Type, Issue

class IssueForm(forms.ModelForm):
    status = forms.ModelChoiceField(
        queryset=Status.objects.all(),
        label='Статус'
    )
    type = forms.ModelMultipleChoiceField(
        queryset=Type.objects.all(),
        label='Тип'
    )
    class Meta:
        model = Issue
        fields = ('summary', 'description','status', 'type')

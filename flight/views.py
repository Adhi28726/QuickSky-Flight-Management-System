from django.shortcuts import render
from django import forms
from .models import Flight

class SearchForm(forms.Form):
    source = forms.CharField(max_length=20)
    destination = forms.CharField(max_length=16)
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

def home(request):
    form = SearchForm(request.GET or None)
    flights = Flight.objects.none()
    if form.is_valid():
        data = form.cleaned_data
        flights = Flight.objects.filter(source__icontains=data['source'], destination__icontains=data['destination'], date=data['date']).order_by('departure')
    return render(request, 'home.html', {'form': form, 'flights': flights})

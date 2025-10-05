from django.shortcuts import render
from .models import TravelOption

def travel_list(request):
    travels = TravelOption.objects.all()
    return render(request, 'travel/travel_list.html', {'travels': travels})

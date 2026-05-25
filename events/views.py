from django.shortcuts import render, redirect
from .forms import EventRegistrationForm

def register_event(request):
    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('event_list')  # Redirect to a list of events or a success page
    else:
        form = EventRegistrationForm()
    
    return render(request, 'events/event_form.html', {'form': form})
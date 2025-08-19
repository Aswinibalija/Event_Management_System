from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, EventForm
from .models import Event

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("event_list")
    else:
        form = RegisterForm()
    return render(request, "events/register.html", {"form": form})

@login_required
def event_list(request):
    events = Event.objects.all().order_by("date", "time")
    return render(request, "events/event_list.html", {"events": events})

@login_required
def create_event(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            return redirect("event_list")
    else:
        form = EventForm()
    return render(request, "events/create_event.html", {"form": form})

@login_required
def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, "events/event_detail.html", {"event": event})


@login_required
def create_event(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            return redirect("events:event_list")   # ✅ fix here
    else:
        form = EventForm()
    return render(request, "events/create_event.html", {"form": form})


from django.contrib import messages
from django.shortcuts import redirect, render

from .models import RSVP


def home(request):
    return render(request, "wedding/home.html", {
        "couple_name": "Jen & Simon",
        "event_date": "Saturday, 14 September 2026",
        "venue": "",
    })


def rsvp(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        attending = request.POST.get("attending") == "on"
        guests = request.POST.get("guests", 1)
        dietary_requirements = request.POST.get("dietary_requirements", "").strip()

        if name and email:
            RSVP.objects.create(
                name=name,
                email=email,
                attending=attending,
                guests=int(guests or 1),
                dietary_requirements=dietary_requirements,
            )
            messages.success(request, "Thank you for your RSVP!")
            return redirect("rsvp")

    return render(request, "wedding/rsvp.html", {
        "couple_name": "Jen & Simon",
    })

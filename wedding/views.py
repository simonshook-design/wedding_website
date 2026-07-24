from django.contrib import messages
from django.shortcuts import redirect, render

from .models import RSVP


def home(request):
    return render(request, "wedding/home.html", {
        "couple_name": "Jen & Simon",
        "event_date": "Saturday, 18 September 2027",
        "venue": "Forgotten Barrel Winery, Escondido, CA",
    })


def our_story(request):
    return render(request, "wedding/our_story.html", {
        "couple_name": "Jen & Simon",
        "event_date": "Saturday, 18 September 2027",
        "venue": "Forgotten Barrel Winery, Escondido, CA",
    })


def contact(request):
    return render(request, "wedding/contact.html", {
        "couple_name": "Jen & Simon",
        "event_date": "Saturday, 18 September 2027",
        "venue": "Forgotten Barrel Winery, Escondido, CA",
    })


def rsvp(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        attending = request.POST.get("attending") == "on"
        guests = request.POST.get("guests", 1)
        dietary_requirements = request.POST.get("dietary_requirements", "").strip()
        dietary_requirements_other = request.POST.get("dietary_requirements_other", "").strip()

        if name and email:
            RSVP.objects.create(
                name=name,
                email=email,
                attending=attending,
                guests=int(guests or 1),
                dietary_requirements=dietary_requirements,
                dietary_requirements_other=dietary_requirements_other,
            )
            messages.success(request, "Thank you for your RSVP!")
            return redirect("rsvp")

    return render(request, "wedding/rsvp.html", {
        "couple_name": "Jen & Simon",
    })

def travel_info(request):
    return render(request, "wedding/travel_info.html", {
        "couple_name": "Jen & Simon",
        "event_date": "Saturday, 18 September 2027",
        "venue": "Forgotten Barrel Winery, Escondido, CA",
    })

def faq(request):
    return render(request, "wedding/faq.html", {
        "couple_name": "Jen & Simon",
        "event_date": "Saturday, 18 September 2027",
        "venue": "Forgotten Barrel Winery, Escondido, CA",
    })

def ceremony(request):
    return render(request, "wedding/ceremony.html", {
        "couple_name": "Jen & Simon",
        "event_date": "Saturday, 18 September 2027",
        "venue": "Forgotten Barrel Winery, Escondido, CA",
    })
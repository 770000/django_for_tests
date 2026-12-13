from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Pet


def _get_or_create_pet(user):
    pet, _ = Pet.objects.get_or_create(owner=user)
    return pet


@login_required
def pet_page(request):
    pet = _get_or_create_pet(request.user)
    return render(request, "pets/pet.html", {"pet": pet})


@login_required
@require_POST
def advance_time(request):
    pet = get_object_or_404(Pet, owner=request.user)
    pet.advance_hour()
    return redirect("pet_page")


@login_required
@require_POST
def feed_pet(request):
    pet = get_object_or_404(Pet, owner=request.user)
    pet.feed()
    return redirect("pet_page")


@login_required
@require_POST
def talk_pet(request):
    pet = get_object_or_404(Pet, owner=request.user)
    pet.talk()
    return redirect("pet_page")

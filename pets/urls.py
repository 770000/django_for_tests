from django.urls import path

from . import views

urlpatterns = [
    path("", views.pet_page, name="pet_page"),
    path("advance/", views.advance_time, name="advance_time"),
    path("feed/", views.feed_pet, name="feed_pet"),
    path("talk/", views.talk_pet, name="talk_pet"),
]

from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    # path("about/", views.about, name = "about"),
    # path("dashboard/", views.dashboard, name="dashboard"),
    path("create/",views.create, name="create"),
    path("edit/<int:id>/", views.edit_task, name="edit"),
    path("delete/<int:id>/", views.delete_task, name="delete"),
]
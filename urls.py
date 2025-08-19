from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = "events"   # 🔥 required for namespace

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="events/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    path("", views.event_list, name="event_list"),
    path("create/", views.create_event, name="create_event"),
    path("event/<int:pk>/", views.event_detail, name="event_detail"),
]

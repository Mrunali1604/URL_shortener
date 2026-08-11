from django.urls import path
from .import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name = 'index'),
    path('add/', views.add, name = 'add'),
    path('<str:short_code>', views.shorten, name = 'shorten'),
    path('stats/<str:short_code>', views.stats, name='stats'),
    path("dashboard/<str:short_code>", views.dashboard, name="dashboard"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("my-urls/", views.my_urls, name="my_urls"),
    path("delete/<str:short_code>/", views.delete_url, name="delete_url"),
    path("update/<str:short_code>", views.update_link, name="update_link"),
    path("logout/", views.logout_view, name="logout")
    
    
]
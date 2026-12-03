from django.contrib import admin
from django.urls import include, path
from pages import views

urlpatterns = [
    path("", views.home, name="home"),
    path("index/", views.index, name="index"),
    path("hello/", views.hello, name="hello"),
    path("hello/plain/", views.plain, name="plain"),
    path("flatpages/", include("django.contrib.flatpages.urls")),
    path("admin/", admin.site.urls),
]

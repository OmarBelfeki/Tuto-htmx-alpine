from django.urls import path
from . import views

urlpatterns = [
    path('contact/1', views.contact_detail, name='contact_detail'),
    path('contact/1/edit', views.contact_edit, name='contact_edit'),
    path('contact/1/update', views.contact_update, name='contact_update'),
]
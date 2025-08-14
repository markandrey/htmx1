from django.urls import path
from . import views


app_name = 'main'


urlpatterns = [
    path('', views.index, name='index'),
    path('contacts/', views.contacts, name='contacts'),
    path('contacts/new/', views.new_contact, name='new_contact'),
    path('contacts/<int:contact_id>/', views.contacts_view, name='contacts_view'),
    path('contacts/<int:contact_id>/edit/', views.contacts_edit, name='contacts_edit'),
    # path('contacts/<int:contact_id>/', views.contacts_delete, name='contacts_delete'),
]

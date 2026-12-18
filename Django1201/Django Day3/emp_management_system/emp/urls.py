from django.urls import path
from . import views  #we are importing view.py file from same folder itself

urlpatterns = [
    path('add_employee/', views.add_employee, name='add_employee'),
]
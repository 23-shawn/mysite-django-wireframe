from django.urls import path
from . import views

urlpatterns = [
    path('report/', views.report_fault, name='report_fault'),
    path('track/', views.track_fault, name='track_fault'),
]
from django.urls import path
from gst_service.views import get_gst_data

urlpatterns = [
    path('api/gst-search/', get_gst_data, name='gst_search'),
]
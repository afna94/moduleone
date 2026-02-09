from django.urls import path
from .views import LeafListCreateAPIView, LeafDetailAPIView

urlpatterns = [
    path('leaf/', LeafListCreateAPIView.as_view()),
    path('leaf/<int:id>/', LeafDetailAPIView.as_view()),
]

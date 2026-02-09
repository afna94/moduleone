from django.urls import path
from .views import LeafListCreateAPIView, LeafDetailAPIView ,LoginView,RegisterView

urlpatterns = [
    path('leaf/', LeafListCreateAPIView.as_view()),
    path('leaf/<int:id>/', LeafDetailAPIView.as_view()),
    path('leaf/login/',LoginView.as_view()),
    path('leaf/register/',RegisterView.as_view()),
]

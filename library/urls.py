from django.urls import path
from .views import  (
    bookCreateView,
    bookListView,
    bookDetailView,
    bookUpdateView,
    bookDeleteView,)

urlpatterns = [
    path('book/<int:pk>/delete/', bookDeleteView.as_view(), name='bookDelete'),
    path('', bookListView.as_view(), name='home'),
    path('book/new/', bookCreateView.as_view(), name='bookCreate'),
    path('book/<int:pk>/', bookDetailView.as_view(), name='bookDetail'),
    path('book/<int:pk>/edit/', bookUpdateView.as_view(), name='bookEdit'),
]

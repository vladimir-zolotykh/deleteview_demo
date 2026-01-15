# books/urls.py
from django.urls import path
from .views import BookListView, BookDeleteView

urlpatterns = [
    path("", BookListView.as_view(), name="book-list"),
    path("book/<int:pk>/delete/", BookDeleteView.as_view(), name="book-delete"),
]

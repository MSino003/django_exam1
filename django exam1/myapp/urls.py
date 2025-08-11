from django.urls import path
from .views import * 

urlpatterns = [
    path('create_book/', create_book, name='create-book'),
    path('get_book/', get_books, name='get-books'),
]
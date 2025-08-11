from django.shortcuts import render, redirect
from .models import Book

def get_books(request):
    book = Book.objects.all()
    return render(request, 'books.html', {'books': book})


def create_book(request):
    book = Book()
    if request.method == 'POST':
        title = request.POST.get('title')
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')
        photo = request.FILES.get('photo')
        video = request.FILES.get('video')
        Book.objects.create(title=title, quantity=quantity, price=price, photo=photo, video=video)
        return redirect('get-books')
    return render(request, 'create_book.html', {'book': book})


   

# Create your views here.

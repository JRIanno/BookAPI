from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer
from django.shortcuts import render, redirect


@api_view(['GET','POST'])
def book_list(request):
	if request.method == 'GET':
		books = Book.objects.all()
		serializer = BookSerializer(books, many=True)
		return Response(serializer.data)

	elif request.method == 'POST':
		serializer = BookSerializer(data=request.data)
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data, status=status.HTTP_201_CREATED)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def home_view(request):
	if request.method == 'POST':
		title = request.POST.get('title')
		author = request.POST.get('author')
		if title and author:
			Book.objects.create(title=title, author=author)
		return redirect ('home')
	books = Book.objects.all()
	return render(request, 'books/index.html', {'books':books})

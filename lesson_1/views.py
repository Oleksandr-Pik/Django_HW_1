from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

# Create your views here.

def start_page(request: HttpRequest):
    return HttpResponse('''
                        <h1>This is Lesson_1 page</h1>
                        <p>Hello World!</p>
                        <p>Django є одним з найбільших framework на Python</p>
                        <hr>
    ''')

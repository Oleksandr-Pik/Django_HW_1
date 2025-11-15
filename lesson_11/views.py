from django.http import HttpRequest, HttpResponse


def index(request: HttpRequest):
    return HttpResponse("<h1>This is Lesson_11 page</h1>")

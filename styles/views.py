from django.shortcuts import render

persons = [
    {'name': 'John', 'age': 38},
    {'name': 'Martha', 'age': 45},
    {'name': 'Lolita', 'age': 16},
    {'name': 'Troy', 'age': 92},
    {'name': 'Xander', 'age': 62},
    ]

def index(request):
    context = {}
    return render(request, "styles/base.html", context)

def plain(request):
    context = {'persons': persons}
    return render(request, "styles/plain.html", context)

def bootstrap(request):
    context = {'persons': persons}
    return render(request, "styles/bootstrap.html", context)



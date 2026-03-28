from django.shortcuts import render

counter = 0

def home(request):
    global counter
    if request.method == "POST":
        counter += 1
    return render(request, 'home.html', {'count': counter})
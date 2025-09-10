from django.shortcuts import render
from .forms import HelloWorldForm

def hello_world_view(request):
    if request.method == 'POST':
        form = HelloWorldForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            return render(request, 'hello_world_app/hello.html', {'name': name})
    else:
        form = HelloWorldForm()
    
    return render(request, 'hello_world_app/hello.html', {'form': form})
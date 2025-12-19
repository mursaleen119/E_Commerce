from django.contrib.auth import login
from django.shortcuts import redirect, render
from .forms import UnifieldUserForm

def signup_view(request):
    if request.method == 'POST':
        form = UnifieldUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
        return redirect('home')
    else:
        form = UnifieldUserForm()
    return render(request, 'registration/signup.html', {'form': form})


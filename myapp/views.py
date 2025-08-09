from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def home(request):
    return HttpResponse("Welcome to the User Profile Manager!")


@login_required
def profile_view(request):
    profile = request.user.profile  # Access related Profile object
    return render(request, 'profiles/profile.html', {'profile': profile})
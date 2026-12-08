from django.conf import settings
from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, "index.html", {"public_preview": settings.PUBLIC_PREVIEW})
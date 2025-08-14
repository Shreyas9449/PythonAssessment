from django.shortcuts import render, redirect, get_object_or_404
from .forms import URLForm
from .models import ShortURL
from django.http import HttpResponseRedirect
from django.conf import settings

def home(request):
    if request.method == "POST":
        form = URLForm(request.POST)
        if form.is_valid():
            original_url = form.cleaned_data["original_url"]
            short_obj, created = ShortURL.objects.get_or_create(original_url=original_url)
            base_url = getattr(settings, "BASE_URL", "http://127.0.0.1:8000")
            short_link = f"{base_url}/{short_obj.short_code}"
            return render(request, "shortener/shortened.html", {"short_url": short_link})
    else:
        form = URLForm()
    return render(request, "shortener/home.html", {"form": form})

def redirect_url(request, code):
    short_obj = get_object_or_404(ShortURL, short_code=code)
    return HttpResponseRedirect(short_obj.original_url)
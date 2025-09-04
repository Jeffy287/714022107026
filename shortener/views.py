
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, Http404
from .models import ShortURL

def home(request):
	if request.method == 'POST':
		original_url = request.POST.get('original_url')
		if original_url:
			obj, created = ShortURL.objects.get_or_create(original_url=original_url)
			return render(request, 'shortener/home.html', {'short_url': request.build_absolute_uri(f'/{obj.short_code}'), 'original_url': original_url})
	return render(request, 'shortener/home.html')

def redirect_short_url(request, short_code):
	obj = get_object_or_404(ShortURL, short_code=short_code)
	return redirect(obj.original_url)

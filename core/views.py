from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Document
from django import forms


class UploadForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['title', 'file']


def index(request):
    docs = Document.objects.all().order_by('-uploaded_at')
    return render(request, 'core/index.html', {'docs': docs})


def upload_file(request):
    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = UploadForm()
    return render(request, 'core/upload.html', {'form': form})

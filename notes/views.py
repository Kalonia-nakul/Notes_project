from django.contrib.messages.context_processors import messages
from django.shortcuts import render , redirect
from django.contrib import messages
import datetime
from .models import Notes
from .forms import NoteForm


# Create your views here.

def home(request):
    payload = {}
    list = Notes.objects.all()

    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('http://127.0.0.1:8000/notes/')

    form = NoteForm()
    payload['list'] = list
    payload['form'] = form

    return render(request, 'home.html' , payload )

def delete(request , id ):
    if request.method == "POST":
        form = Notes.objects.get(id = id)
        form.delete()
        messages.info(request , 'Successfully deleted Note')
        return redirect('http://127.0.0.1:8000/notes/')
    else :
        messages.info(request , 'Error deleting Note')
        return redirect('http://127.0.0.1:8000/notes/')
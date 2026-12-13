from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from .models import Note


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "registration/success.html")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


@login_required
def home(request):
    query = request.GET.get("q", "")

    if query:
        # FLAW 1: SQL Injection (A03) - VULNERABLE
        sql = (
            "SELECT * FROM notes_note "
            "WHERE owner_id = %s "
            "AND title LIKE '%%%s%%'"
            % (request.user.id, query)
        )
        notes = Note.objects.raw(sql)

        # FIX:
        # notes = Note.objects.filter(
        #     owner=request.user,
        #     title__icontains=query
        # )
    else:
        notes = Note.objects.filter(owner=request.user)

    return render(request, "notes/home.html", {"notes": notes})


@login_required
def note_detail(request, note_id):
    # FLAW 2: Broken Access Control (A01) - VULNERABLE
    # Any logged-in user can open any note by changing the id in the URL.
    note = get_object_or_404(Note, id=note_id)

    # FIX:
    # note = get_object_or_404(Note, id=note_id, owner=request.user)

    return render(request, "notes/detail.html", {"note": note})


# FLAW 5: CSRF (not in OWASP list, allowed by the course) - VULNERABLE
# FIX: remove the @csrf_exempt line below and add {% csrf_token %} to the form.
@csrf_exempt
@login_required
def add_note(request):
    if request.method == "POST":
        Note.objects.create(
            owner=request.user,
            title=request.POST.get("title", ""),
            content=request.POST.get("content", ""),
        )
    return redirect("/")


def debug_error(request):
    raise Exception("Intentional test error")
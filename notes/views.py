from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm

from .models import Note



def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return render(request, "registration/success.html")
    else:
        form = UserCreationForm()

    return render(
        request,
        "registration/register.html",
        {"form": form},
    )

@login_required
def home(request):
    query = request.GET.get("q", "")

    if query:
        # VULNERABLE VERSION — kept commented out for the project:
        #
        # sql = (
        #     "SELECT * FROM notes_note "
        #     "WHERE owner_id = %s "
        #     "AND title LIKE '%%%s%%'"
        #     % (request.user.id, query)
        # )
        #
        # notes = Note.objects.raw(sql)

        # FIX:
        notes = Note.objects.filter(
            owner=request.user,
            title__icontains=query
        )
    else:
        notes = Note.objects.filter(
            owner=request.user
        )

    return render(
        request,
        "notes/home.html",
        {"notes": notes}
    )

def debug_error(request):
    raise Exception("Intentional test error")

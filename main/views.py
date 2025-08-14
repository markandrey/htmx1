from django.contrib import messages
from django.http import HttpResponseNotAllowed, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from main.forms import NewContactForm
from main.models import Contact


def index(request):
    return render(request, 'main/index.html')


def contacts(request):
    search = request.GET.get("q", None)
    if search:
        contacts_set = Contact.objects.filter(first_name=search)
    else:
        contacts_set = Contact.objects.all()

    context = {
        'contacts': contacts_set
    }
    return render(request, 'main/index.html', context)


def new_contact(request):
    if request.method == 'POST':
        form = NewContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Created New Contact!")
            return redirect('main:contacts')
        else:
            # Если форма не валидна, показываем ошибки
            return render(request, "main/new.html", {'form': form})

    form = NewContactForm()
    return render(request, 'main/new.html', {'form': form})


def contacts_view(request, contact_id):
    contact = get_object_or_404(Contact, id=contact_id)
    if request.method != 'DELETE':
        return render(request, "main/show.html", {'contact': contact})

    # Только для DELETE-запросов:
    email = contact.email
    contact.delete()
    messages.success(request, f"Contact {email} was deleted successfully")

    return HttpResponseRedirect(reverse('main:contacts'), status=303)


def contacts_edit(request, contact_id):
    contact = get_object_or_404(Contact, id=contact_id)

    if request.method == 'POST':
        # Важно передать instance для обновления существующего контакта
        form = NewContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            messages.success(request, "Contact updated successfully!")
            return redirect('main:contacts')
    else:
        # GET-запрос - заполняем форму существующими данными
        form = NewContactForm(instance=contact)

    return render(request, "main/edit.html", {'form': form, 'contact': contact})


# def contacts_delete(request, contact_id):
#     if request.method != 'DELETE':
#         return HttpResponseNotAllowed(['DELETE'])

#     # Только для DELETE-запросов:
#     contact = get_object_or_404(Contact, id=contact_id)
#     email = contact.email
#     contact.delete()
#     messages.success(request, f"Contact {email} was deleted successfully")

#     return HttpResponseRedirect(reverse('main:contacts'), status=303)

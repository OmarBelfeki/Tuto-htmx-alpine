from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.views.decorators.http import require_http_methods

# Fake database
contact = {
    "firstName": "Joe",
    "lastName": "Blow",
    "email": "joe@blow.com"
}

def contact_detail(request):
    return render(request, 'contacts/detail.html', {'contact': contact})

def contact_edit(request):
    return render(request, 'contacts/edit.html', {'contact': contact})

@require_http_methods(["POST"])
def contact_update(request):
    contact['firstName'] = request.POST.get('firstName')
    contact['lastName'] = request.POST.get('lastName')
    contact['email'] = request.POST.get('email')
    return render(request, 'contacts/detail.html', {'contact': contact})

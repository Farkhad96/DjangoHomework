from django.shortcuts import render


def home(request):
    return render(request, 'catalog/home.html')


def contacts(request):
    context = {}
    if request.method == 'POST':
        context['success'] = True
        context['form_data'] = {
            'name': request.POST.get('name', ''),
            'phone': request.POST.get('phone', ''),
            'message': request.POST.get('message', ''),
        }
    return render(request, 'catalog/contacts.html', context)

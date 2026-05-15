from django.shortcuts import render

from catalog.models import Contact, Product


def home(request):
    latest_products = Product.objects.order_by('-created_at')[:5]
    print('Последние 5 созданных продуктов:')
    for product in latest_products:
        print(f'  - {product.name} (цена: {product.price}, категория: {product.category})')

    return render(request, 'catalog/home.html', {'products': latest_products})


def contacts(request):
    context = {'contact': Contact.objects.first()}
    if request.method == 'POST':
        context['success'] = True
        context['form_data'] = {
            'name': request.POST.get('name', ''),
            'phone': request.POST.get('phone', ''),
            'message': request.POST.get('message', ''),
        }
    return render(request, 'catalog/contacts.html', context)

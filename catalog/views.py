from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from catalog.forms import ProductForm
from catalog.models import Contact, Product

PRODUCTS_PER_PAGE = 3


def home(request):
    product_list = Product.objects.all()
    paginator = Paginator(product_list, PRODUCTS_PER_PAGE)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'catalog/home.html', {'page_obj': page_obj})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'catalog/product_detail.html', {'product': product})


def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('catalog:home')
    else:
        form = ProductForm()

    return render(request, 'catalog/product_form.html', {'form': form})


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

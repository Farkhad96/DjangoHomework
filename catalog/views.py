from django.shortcuts import render
from django.urls import reverse_lazy
from django.core.exceptions import PermissionDenied
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from catalog.forms import ProductForm
from catalog.models import Contact, Product

PRODUCTS_PER_PAGE = 3


class HomeView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    paginate_by = PRODUCTS_PER_PAGE


class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:home')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:home')

    def dispatch(self, request, *args, **kwargs):
        product = self.get_object()
        is_owner = request.user.is_authenticated and product.owner == request.user
        is_moderator = request.user.has_perm('catalog.can_unpublish_product')
        if not (is_owner or is_moderator):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('catalog:home')
    context_object_name = 'product'

    def dispatch(self, request, *args, **kwargs):
        product = self.get_object()
        is_owner = request.user.is_authenticated and product.owner == request.user
        can_delete_any = request.user.has_perm('catalog.delete_product')
        is_moderator = request.user.has_perm('catalog.can_unpublish_product')
        if not (is_owner or can_delete_any or is_moderator):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class ContactsView(View):
    template_name = 'catalog/contacts.html'

    def get(self, request):
        return render(request, self.template_name, {'contact': Contact.objects.first()})

    def post(self, request):
        return render(
            request,
            self.template_name,
            {
                'contact': Contact.objects.first(),
                'success': True,
                'form_data': {
                    'name': request.POST.get('name', ''),
                    'phone': request.POST.get('phone', ''),
                    'message': request.POST.get('message', ''),
                },
            },
        )

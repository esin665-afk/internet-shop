from django.shortcuts import render
from .models import Product, Contact
from .forms import ProductForm
from django.views.generic import TemplateView, ListView
from django.views import View
from django.views.generic import DetailView, CreateView
from django.urls import reverse_lazy


class ProductListView(ListView):
    model = Product
    template_name = 'home.html'
    context_object_name = 'products'
    paginate_by = 6
    ordering = ['id'] # <-- ДОБАВИЛИ ЭТО

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Эта строчка выведет в терминал то, что передается в шаблон
        print("ОТЛАДКА В ТЕРМИНАЛЕ: products =", context['products'])
        return context


class ContactsView(View):
    """Страница с контактами и обработкой формы."""

    def get(self, request):
        # Логика для GET-запроса (когда просто открываем страницу)
        contact = Contact.objects.first()
        context = {
            'contact': contact,
        }
        return render(request, 'contacts.html', context)

    def post(self, request):
        # Логика для POST-запроса (когда пользователь отправил сообщение)
        contact = Contact.objects.first()
        name = request.POST.get('name')
        message = request.POST.get('message')
        print(f"Получено сообщение от {name}: {message}")

        context = {
            'success': True,
            'sender_name': name,
            'contact': contact,
        }
        return render(request, 'contacts.html', context)


class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'add_product.html'
    success_url = reverse_lazy('catalog:home')


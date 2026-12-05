from django.shortcuts import render, get_object_or_404, redirect # <-- добавили redirect
from .models import Product, Contact
from .forms import ProductForm
from django.core.paginator import Paginator


def home(request):
    # Получаем все товары
    product_list = Product.objects.all()

    # Создаем пагинатор: по 6 товаров на страницу
    paginator = Paginator(product_list, 6)

    # Получаем номер текущей страницы из GET-запроса (например, ?page=2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'products': page_obj,  # Передаем в шаблон объект страницы (page_obj), а не весь список
    }
    return render(request, 'home.html', context)


def contacts(request):
    # Получаем контактные данные из БД (Доп. задание часть 2)
    contact = Contact.objects.first()

    if request.method == 'POST':
        name = request.POST.get('name')
        message = request.POST.get('message')
        print(f"Получено сообщение от {name}: {message}")

        context = {
            'success': True,
            'sender_name': name,
            'contact': contact,
        }
        return render(request, 'contacts.html', context)

    context = {
        'contact': contact,
    }
    return render(request, 'contacts.html', context)


# --- ВОТ ЭТУ ФУНКЦИЮ МЫ ДОБАВИЛИ (Задание 1) ---
def product_detail(request, pk):
    """Детальная страница товара."""
    # Достаем товар по ID (pk) или выдаем ошибку 404, если его нет
    product = get_object_or_404(Product, pk=pk)

    # Передаем товар в шаблон через контекст
    context = {
        'product': product
    }
    return render(request, 'product_detail.html', context)

def add_product(request):
    """Страница добавления нового товара."""
    if request.method == 'POST':
        # Передаем данные из формы и файлы (картинки)
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save() # Сохраняем в базу данных
            return redirect('catalog:home') # Перенаправляем на главную
    else:
        form = ProductForm()

    return render(request, 'add_product.html', {'form': form})

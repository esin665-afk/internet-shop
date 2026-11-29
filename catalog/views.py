from django.shortcuts import render
from .models import Product, Contact  # Добавь импорт моделей


def home(request):
    # Выборка последних 5 продуктов (Доп. задание часть 1)
    products = Product.objects.all().order_by('-created_at')[:5]

    # Вывод в консоль
    for product in products:
        print(f"{product.id}: {product.name} - {product.price} руб.")

    context = {
        'products': products,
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

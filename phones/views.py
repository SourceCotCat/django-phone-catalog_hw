from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from phones.models import Phone


def show_catalog(request):
    template = 'catalog.html'
    phones = Phone.objects.all() # получаем все телефоны 

    # сортировка
    sort = request.GET.get('sort') # первый get обращение к атрибуту, второй метод словаря 
    if sort == 'name':
        phones = phones.order_by('name')
    elif sort == 'min_price':
        phones = phones.order_by('price')
    elif sort == 'max_price':
        phones = phones.order_by('-price')    

    context = {
        'phones': phones
    }

    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'
    phone = get_object_or_404(Phone, slug=slug) # получаем телефон по slug иначе вернем 404
    context = {
        'phone': phone
    }
    return render(request, template, context)

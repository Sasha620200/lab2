from django.shortcuts import render


def home(request):
    context = {
        'page_title': 'Home',
        'heading': 'Головна сторінка',
        'content': 'Це головна сторінка мого Django-проєкту.',
        'is_home': True,
        'pages': [
            {'title': 'Про сайт', 'url_name': 'about'},
            {'title': 'Контакти', 'url_name': 'contacts'},
            {'title': 'Новини', 'url_name': 'news'},
        ]
    }

    return render(request, 'pages/page.html', context)


def about(request):
    context = {
        'page_title': 'About',
        'heading': 'Про сайт',
        'content': 'На цій сторінці описано інформацію про мій Django-проєкт.',
        'is_home': False,
    }

    return render(request, 'pages/page.html', context)


def contacts(request):
    context = {
        'page_title': 'Contacts',
        'heading': 'Контакти',
        'content': 'Тут може бути контактна інформація автора сайту.',
        'is_home': False,
    }

    return render(request, 'pages/page.html', context)


def news(request):
    context = {
        'page_title': 'News',
        'heading': 'Новини',
        'content': 'На цій сторінці будуть новини або інший контент сайту.',
        'is_home': False,
    }

    return render(request, 'pages/page.html', context)
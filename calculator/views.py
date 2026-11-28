from decimal import Decimal, InvalidOperation

from django.shortcuts import render


def calculator(request):
    context = {
        'number_a': '',
        'number_b': '',
        'operation': 'add',
    }

    if request.method == 'POST':
        number_a = request.POST.get('number_a', '').strip()
        number_b = request.POST.get('number_b', '').strip()
        operation = request.POST.get('operation', 'add')

        context.update({
            'number_a': number_a,
            'number_b': number_b,
            'operation': operation,
        })

        try:
            a = Decimal(number_a)
            b = Decimal(number_b)

            if operation == 'add':
                result = a + b
            elif operation == 'subtract':
                result = a - b
            elif operation == 'multiply':
                result = a * b
            elif operation == 'divide':
                if b == 0:
                    context['error'] = 'Nolga bo‘lish mumkin emas.'
                    return render(request, 'calculator/calculator.html', context)
                result = a / b
            else:
                context['error'] = 'Amal noto‘g‘ri tanlandi.'
                return render(request, 'calculator/calculator.html', context)

            context['result'] = format(result.normalize(), 'f')
        except InvalidOperation:
            context['error'] = 'Iltimos, ikkala sondan ham to‘g‘ri son kiriting.'

    return render(request, 'calculator/calculator.html', context)

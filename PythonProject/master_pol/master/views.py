from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from .models import Partner, PartnerType, Address, PartnerProduct
from .forms import PartnerForm, SaleForm


def partner_list(request):
    """Список партнеров"""
    partners = Partner.objects.all().select_related('type', 'address')
    return render(request, 'master/partner_list.html', {
        'partners': partners,
        'active_tab': 'partners'
    })


def partner_create(request):
    """Создание нового партнера"""
    if request.method == 'POST':
        form = PartnerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Партнер успешно добавлен!')
            return redirect('partner_list')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = PartnerForm()

    return render(request, 'master/partner_form.html', {
        'form': form,
        'title': 'Добавление партнера',
        'active_tab': 'partners'
    })


def partner_edit(request, pk):
    """Редактирование партнера"""
    partner = get_object_or_404(Partner, pk=pk)

    if request.method == 'POST':
        form = PartnerForm(request.POST, instance=partner)
        if form.is_valid():
            form.save()
            messages.success(request, 'Данные партнера успешно обновлены!')
            return redirect('partner_list')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = PartnerForm(instance=partner)

    return render(request, 'master/partner_form.html', {
        'form': form,
        'title': 'Редактирование партнера',
        'partner': partner,
        'active_tab': 'partners'
    })


def partner_delete(request, pk):
    """Удаление партнера"""
    partner = get_object_or_404(Partner, pk=pk)

    if request.method == 'POST':
        partner_name = partner.name
        partner.delete()
        messages.success(request, f'Партнер "{partner_name}" успешно удален!')
        return redirect('partner_list')

    return render(request, 'master/partner_confirm_delete.html', {
        'partner': partner,
        'active_tab': 'partners'
    })


def sales_history(request):
    """История продаж"""
    sales = PartnerProduct.objects.all().select_related('partner', 'product')

    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Продажа успешно добавлена!')
            return redirect('sales_history')
    else:
        form = SaleForm()

    return render(request, 'master/sales_history.html', {
        'sales': sales,
        'form': form,
        'active_tab': 'sales'
    })
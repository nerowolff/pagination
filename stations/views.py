from django.shortcuts import render, redirect
from django.urls import reverse
import csv
from django.core.paginator import Paginator


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    # получите текущую страницу и передайте ее в контекст
    # также передайте в контекст список станций на странице
    with open('data-398-2018-08-30.csv',encoding='utf-8') as f:
        data_list=[]
        reader = csv.DictReader(f)
        for row in reader:
            data_list.append(row)
    page_number= int(request.GET.get('page',1))
    pagi= Paginator(data_list,10)
    page=pagi.get_page(page_number)
    # print(page.object_list)
    context = {
        'bus_stations': page.object_list,
        'page': page,
    }
    return render(request, 'stations/index.html', context)

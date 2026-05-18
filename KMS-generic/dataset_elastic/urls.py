from django.urls import re_path, path

from dataset_elastic import views

urlpatterns = [
    # url(r'^index', views.index, name='index'),
    re_path(r'^rest', views.rest, name='rest'),
    re_path(r'^genericsearch', views.genericsearch, name='genericsearch'),
    #re_path(r'^genericsearch/save_csv/', views.save_csv, name='save_csv'),
    re_path('submit_ratings/', views.submit_ratings, name='submit_ratings'),
]

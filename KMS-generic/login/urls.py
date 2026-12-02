# from django.urls import path
# from . import views
# from django.urls import re_path as url

# app_name = 'users'

# urlpatterns = [
#     #path('register/', views.register_view, name="register"),
#     #path('login', views.login_view, name="login"),

#     url('login', views.login_view, name='login'),
#     url('logout', views.logout_view, name='logout')
# ]


from django.urls import path
from . import views
from django.urls import re_path as url

app_name = 'users'


urlpatterns = [
    url('login', views.login_view, name='login'),
    url('logout', views.logout_view, name='logout'),
    path('aai/callback/', views.aai_callback_view, name='aai_callback'),
]
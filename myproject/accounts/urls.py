from django.urls import path
from accounts import views

urlpatterns=[
    path('',views.create_user,name="create_user"),
    path('login/',views.login_view,name="login"),
]
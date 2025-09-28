from django.contrib import admin
from django.urls import path, include
from posts.views import post_list   # если используешь функциональную вью для корня

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout и т.д.
    path('', include('posts.urls')),  # корень приложения posts - главная сайта
]

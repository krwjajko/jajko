from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from .views import login_view


urlpatterns = [
    path('', views.index, name='index'),
    path('category/', views.category_list, name='category'),
    path('category/<int:category_id>/', views.category_gallery, name='category_gallery'),
    path('category/<int:category_id>/add-photo/', views.add_photo_to_category, name='add_photo_to_category'),
    path('login/', login_view, name='login'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)









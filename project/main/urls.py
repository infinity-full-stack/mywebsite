from django.urls import path
from .views import home, new_detail, new_by_category, add_news, update_new, delete_new, add_category, update_category, delete_category

urlpatterns=[
    path('', home, name='home'),
    path('news/add/', add_news, name='create_news'),
    path('news/<int:new_id>/update/', update_new, name='update_news'),
    path('news/<int:new_id>/', new_detail, name='detail'),
    path('categories/<int:category_id>/', new_by_category, name='new_by_category'),
    path('news/<int:new_id>/delete/', delete_new, name='delete_new'),
    path('categories/add/', add_category, name='add_category'),
    path('categories/<int:category_id>/update/', update_category, name='update_category'),
    path('categories/<int:category_id>/delete/', delete_category, name='delete_category'),
]
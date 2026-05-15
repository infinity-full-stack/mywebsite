from django.urls import path
from .views import (home, new_detail, new_by_category, add_news, update_new, delete_new,
                    add_category, update_category, delete_category,
                    save_comment, update_comment, delete_comment,
                    add_like_for_new)

urlpatterns = [
    path('', home, name='home'),
    path('news/add/', add_news, name='create_news'),
    path('news/<int:new_id>/update/', update_new, name='update_news'),
    path('news/<int:new_id>/', new_detail, name='detail'),
    path('categories/<int:category_id>/', new_by_category, name='new_by_category'),
    path('news/<int:new_id>/delete/', delete_new, name='delete_new'),
    path('categories/add/', add_category, name='add_category'),
    path('categories/<int:category_id>/update/', update_category, name='update_category'),
    path('categories/<int:category_id>/delete/', delete_category, name='delete_category'),

    path('news/<int:new_id>/comment/add/', save_comment, name='save_comment'),
    path('news/<int:new_id>/comment/<int:comment_id>/update/', update_comment, name='update_comment'),
    path('news/comment/<int:comment_id>/delete/', delete_comment, name='delete_comment'),

    path('news/add/<int:new_id>/like/', add_like_for_new, name='add_like_for_new'),
]
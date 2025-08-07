from django.urls import path
from . import views

urlpatterns = [
    path('file/<path:path>', views.open_file, name='open_file'),
    path('media/<path:path>', views.open_media, name='open_media'),
    path('tags/add/', views.add_tag_view, name='add_tag'),
    path('tags/remove/', views.remove_tag_view, name='remove_tag'),
    path('', views.renderHTML, name='index'),
    # path('research/<path:path>', views.renderHTML, name='research'),
    # path('results/<path:path>', views.renderHTML, name='results'),
    path('file/<path:path>', views.open_file, name='open_file'),
    path('<path:path>', views.renderHTML, name='path'),
    # path('recursive/', views.recursive, name='recursive_home'),
    # path('recursive/<path:dir_path>', views.recursive, name='recursive'),
    # path('', views.renderFunction, name='home'),
]
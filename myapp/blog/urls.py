from .import views
from django.urls import path

app_name='blog'
urlpatterns = [
    path('',views.index,name='index'),
    path('post/<int:post_id>/',views.detail,name='detail'),
    path('old_url/',views.old_url_view,name='old_url_view'),
    path('new_url/',views.new_url_view,name='new_url_view'),
    path('contact/',views.contact,name='contact'),
    path('about/',views.about,name='about'),

]
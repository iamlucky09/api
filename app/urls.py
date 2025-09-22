from django.contrib import admin
from django.urls import path,include
from .views import courseview,coursedel
from . import views

urlpatterns = [
    path('',courseview,name='courseview'),
    # path('update',coursedel,name='coursedel')
    path("update/<int:course_id>/", views.coursedel, name="update_course"),
    path("show",views.showpage,name='showdata'),
    path("delete/<int:course_id>",views.deleteda,name='delete')

]

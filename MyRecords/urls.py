from django.urls import path
from . import views
app_name = 'MyRecords'
urlpatterns = [
    path('',views.Student_create, name='createStudent')
]
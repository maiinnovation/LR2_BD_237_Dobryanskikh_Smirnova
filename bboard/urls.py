from django.urls import path
from .views import index, rubric_bbs, by_rubric, BbCreateView
urlpatterns = [
    path('add/', BbCreateView.as_view(), name='add'),
    path('<int:rubric_id>/', rubric_bbs),
    path('', index),
    path('add/', add, name='add'),
] 
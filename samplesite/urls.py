from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from bboard.views import index, rubric_bbs, BbCreateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('<int:rubric_id>/', rubric_bbs, name='rubric_bbs'),
    path('add/', BbCreateView.as_view(), name='add'),  # добавлено по гайду
    path('', index, name='index'),
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
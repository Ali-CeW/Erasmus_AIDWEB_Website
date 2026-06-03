from django.contrib import admin
from django.urls import path, re_path, include
from django.conf.urls.i18n import i18n_patterns
from django.views.generic import TemplateView
from pages.views import tool_detail

urlpatterns = [
    path('admin/', admin.site.urls),
]

urlpatterns += i18n_patterns(
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('tool/<slug:tool_slug>/', tool_detail, name='tool_detail'),
    re_path(r'^(?P<page>.+\.html)$', lambda request, page: TemplateView.as_view(template_name=page)(request)),
)

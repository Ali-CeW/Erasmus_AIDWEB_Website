import sys
import os

# Proje klasörünü Python path'e ekle
# cPanel'deki gerçek yolu buraya yaz (örnek: /home/kullanici_adi/erasmus2)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
os.environ.setdefault('DJANGO_DEBUG', 'False')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

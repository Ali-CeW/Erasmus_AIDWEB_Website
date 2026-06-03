from vercel_wsgi import VercelWsgiApp
from config.wsgi import application

app = VercelWsgiApp(application)


def handler(request, response):
    return app(request, response)

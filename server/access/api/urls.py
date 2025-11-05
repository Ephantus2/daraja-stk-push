# urls.py
from django.urls import path
#from .views import generate_mpesa_access_token
from .views import stk_push

urlpatterns = [
    #path('daraja/token/', generate_mpesa_access_token, name='daraja_token'),
    path('callback/', stk_push)
]

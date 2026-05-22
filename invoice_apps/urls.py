from django.urls import path
from . import views

urlpatterns = [
    path('', views.invoice_list, name='invoice_list'),
    path('create/', views.create_invoice, name='create_invoice'),
    path('edit/<int:id>/', views.update_invoice, name='update_invoice'),
    path('delete/<int:id>/', views.delete_invoice, name='delete_invoice'),
    path('view/<int:id>/', views.invoice_detail, name='invoice_detail'),
    path('download/<int:id>/', views.download_invoice, name='download_invoice'),
]
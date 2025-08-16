from django.urls import path
from . import views

urlpatterns = [
    path('my-leaves/', views.LeaveListCreateView.as_view(), name='my-leaves'),
    path('manage-leave/<int:pk>/', views.LeaveApproveRejectView.as_view(), name='manage-leave'),
]

from rest_framework import generics, permissions
from .models import Leave
from .serializers import LeaveSerializer
from .permissions import IsManager

# Employees can view and create their own leave requests
class LeaveListCreateView(generics.ListCreateAPIView):
    serializer_class = LeaveSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Leave.objects.filter(employee=self.request.user)

    def perform_create(self, serializer):
        serializer.save(employee=self.request.user)

# Managers can approve or reject leaves
class LeaveApproveRejectView(generics.UpdateAPIView):
    queryset = Leave.objects.all()
    serializer_class = LeaveSerializer
    permission_classes = [IsManager]

    def perform_update(self, serializer):
        serializer.save(manager=self.request.user)


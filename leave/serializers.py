from rest_framework import serializers
from .models import Leave

class LeaveSerializer(serializers.ModelSerializer):
    employee_name = serializers.ReadOnlyField(source='employee.username')

    class Meta:
        model = Leave
        fields = ['id', 'employee', 'employee_name', 'start_date', 'end_date', 'reason', 'status', 'manager']
        read_only_fields = ['status', 'manager']

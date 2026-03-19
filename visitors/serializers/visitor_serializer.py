from rest_framework import serializers
from visitors.models import Visitor

class VisitorCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Visitor
        fields = ["id", "name", "phone", "visiting_flat", "purpose"]


class VisitorSerializer(serializers.ModelSerializer):
    flat = serializers.CharField(source="visiting_flat.__str__", read_only=True)

    class Meta:
        model = Visitor
        fields = ["id", "name", "phone", "flat", "entry_time", "exit_time"]
from rest_framework import serializers
from .models import Leaf

class LeafSerializer(serializers.ModelSerializer):

    def validate_size(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Size must be greater than 0"
            )
        return value

    class Meta:
        model = Leaf
        fields = '__all__'

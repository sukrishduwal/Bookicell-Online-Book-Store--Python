from django.shortcuts import render

# Create your views here.

from .serializer import *

from rest_framework.views import APIView
from .models import *
from rest_framework.response import Response


class ProductListView(APIView):
    def get(self, request):
        queryset= Product.objects.all()
        serializer= ProductSerializer(queryset, many=True)
        return Response(serializer.data)
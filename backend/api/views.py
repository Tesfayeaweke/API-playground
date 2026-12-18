import json
from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
import json
from products.models import Products
from django.forms.models import model_to_dict
from rest_framework.decorators import api_view
from rest_framework.response import Response
from products.serializers import ProductSerializer


@api_view(["GET"])
def api_home(request,*args,**kwargs):
    
    instance = Products.objects.all().order_by("?").first()

    # if model:
    #     data = model_to_dict(model, fields=['id','title','price','sales_price'])
    serializer_instance = ProductSerializer(instance)
    data = serializer_instance.data
    
    return Response(data)
    



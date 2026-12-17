import json
from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
import json
from products.models import Products
from django.forms.models import model_to_dict

def api_home(request,*args,**kwargs):
    # try:
    #     data = json.loads(request.body) # This wil cause error unless if there is nothing in the body.
    # except Exception:
    #     pass
    # data = {}
    # data["headers"] = dict(request.headers)
    # data["content-type"] = request.content_type
    # data["params"] = dict(request.GET)

    model = Products.objects.all().order_by("?").first()

    data = model_to_dict(model, fields=['id','price'])
    data = json.dumps(data)
    # data = {}

    # if model :
    #     data["id"] = model.id
    #     data["title"] = model.title
    #     data["content"] = model.title
    #     data["price"] = model.price



    
    return HttpResponse(data)
    



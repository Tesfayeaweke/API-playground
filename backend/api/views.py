import json
from django.shortcuts import render
from django.http import JsonResponse
import json

def greetings(request,*args,**kwargs):
    try:
        data = json.loads(request.body) # This wil cause error unless if there is nothing in the body.
    except Exception:
        pass
    data = {}
    data["headers"] = dict(request.headers)
    data["content-type"] = request.content_type
    data["params"] = dict(request.GET)
    
    return JsonResponse(data)
    



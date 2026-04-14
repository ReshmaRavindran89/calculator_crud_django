from django.shortcuts import render

# Create your views here.
from django.views.generic import View
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from json import loads


# Addition :-

@method_decorator(csrf_exempt,name="dispatch")
class AdditionView(View):

    def post(self,request,*args,**kwargs):

        form_data =loads(request.body)

        # json => python native type (use => loads)

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 + n2
        
        data = {"result":result}

        return JsonResponse(data)
    

# subtraction :-

@method_decorator(csrf_exempt,name="dispatch")
class SubtractionView(View):

    def post(self,request,*args,**kwargs):

        form_data = loads(request.body)

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 - n2

        data = {"result":result}

        return JsonResponse(data)
    
# multiplication :-

@method_decorator(csrf_exempt,name="dispatch")
class MultiplicationView(View):

    def post(self,request,*args,**kwargs):

        form_data =loads(request.body)

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 * n2

        data = {"result":result}

        return JsonResponse(data)

# Division :- 

@method_decorator(csrf_exempt,name="dispatch")
class DivisionView(View):

    def post(self,request,*args,**kwargs):

        form_data = loads(request.body)

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 / n2

        data = {"result":result}

        return JsonResponse(data)
    

# floor division :- 

@method_decorator(csrf_exempt,name="dispatch")
class FloorDivisionView(View):

    def post(self,request,*args,**kwargs):

        form_data = loads(request.body)

        n1 = form_data.get("num1")

        n2 = form_data.get("num2")

        result = n1 // n2

        data = {"result":result}

        return JsonResponse(data)

    

# cube :-

@method_decorator(csrf_exempt,name="dispatch")
class CubeView(View):

    def post(self,request,*args,**kwargs):

        form_data = loads(request.body)

        n1 = form_data.get("num1")

        result = n1 ** 3

        data = {"result":result}

        return JsonResponse(data)
    
    
# odd_even :- 

@method_decorator(csrf_exempt,name="dispatch")
class OddEvenView(View):

    def post(self,request,*args,**kwargs):

        form_data = loads(request.body)

        n1 = form_data.get("num1")

        result = "Even" if n1 % 2 == 0 else "Odd"

        data = {"result":result}

        return JsonResponse(data)
    




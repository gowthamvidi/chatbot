
from django.http import JsonResponse
from .chatbot import get_bot_response

def chat(request):
user_message = request.GET.get("message","")
response = get_bot_response(user_message)
return JsonResponse({"response": response})

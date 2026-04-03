from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseNotAllowed
from .services import get_ai_response

# Affiche la page HTML principale
def index(request):
    return render(request, 'ai_app/index.html')

# API qui reçoit les questions du chat en POST
@csrf_exempt
def chat_api(request):
    if request.method == "POST":
        user_message = request.POST.get('message')  # Récupère le texte du formulaire
        ai_reply = get_ai_response(user_message)  # Demande la réponse à Groq
        return JsonResponse({'reply': ai_reply})  # Renvoie la réponse au format JSON
    else:
        return HttpResponseNotAllowed(['POST'])
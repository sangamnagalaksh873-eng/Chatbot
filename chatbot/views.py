import json
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .services import generate_ai_response
# Create your views here.
@login_required
def chat_page(request):
    return render(request, 'chatbot/chat.html')

@login_required
@require_POST
def chat_api(request):
    data = json.loads(request.body)
    message = data.get('message', '').strip()
    if not message:
        return JsonResponse({'error': 'Empty message'}, status=400)
    try:
        reply = generate_ai_response(message)
    except Exception:
        return JsonResponse({'error': 'AI service failed'}, status=500)
    return JsonResponse({'reply': reply})
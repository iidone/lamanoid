from django.shortcuts import render
from django.http import JsonResponse
from .models import LlamaModel
import logging

logger = logging.getLogger(__name__)

llama_model = LlamaModel()

def index(request):
    response_text = "Hello! I'm your AI assistant. Ask me anything and I'll do my best to help you."
    
    if request.method == 'POST':
        query = request.POST.get('query', '')
        logger.info(f"Received query: {query}")
        
        if query:
            try:
                response_text = llama_model.generate_response(query)
                logger.info(f"Generated response: {response_text[:100]}...")
            except Exception as e:
                response_text = f"Error: {str(e)}"
                logger.error(f"Error in view: {e}")
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'response': response_text})
    
    return render(request, "main/index.html", {'response': response_text})
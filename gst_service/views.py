from django.http import JsonResponse
from django_ratelimit.decorators import ratelimit
from .services import SandboxGSTService

@ratelimit(key='ip', rate='5/m', block=True)  # Limit 1 user to 5 searches per minute
def get_gst_data(request):
    gstin = request.GET.get('gstin', '').strip().upper()
    
    if len(gstin) != 15:
        return JsonResponse({"error": "Invalid GSTIN length"}, status=400)

    service = SandboxGSTService()
    result = service.search_gstin(gstin)
    
    if "error" in result:
        return JsonResponse(result, status=500)
        
    return JsonResponse(result)
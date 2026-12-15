from django.http import HttpResponse, JsonResponse


def httptest(request):
    return HttpResponse("<h1>kiram too salampour</h1>")

def jsontest(request):
    return JsonResponse('{kossher}:{salampour}')



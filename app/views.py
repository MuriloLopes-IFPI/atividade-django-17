from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def artigo(request, slug):
    # Deixa os hífens como espaços e capitaliza cada palavra
    titulo = slug.replace('-', ' ').title()
    return HttpResponse(f"Artigo: {titulo}")

from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    params= {'name':'Elon Musk', 'place':'Mars'}
    return render(request,'index.html',params)
    # return HttpResponse("Hello Ji...")

def about(request):
    return HttpResponse("This is about page...")

def removepunc(request):
    djtext= (request.GET.get('text', 'default'))
    print(djtext)
    return HttpResponse('''
        <h1>Remove Punctuations</h1>
        <button onclick="history.back()">Go Back</button>
    ''')
def analyze(request): 
    purpose=[]
    djtext = request.POST.get('text','default')
    removepunc = request.POST.get('removepunc','off')
    fullcaps = request.POST.get('fullcaps','off')
    newlineremover= request.POST.get("newlineremover","off")
    spaceremover=request.POST.get("spaceremover","off")
    charcount=request.POST.get("charcount","off")

    analyze = djtext   # important line

    if removepunc == "on":
        purpose.append("Removed Punctuations")

        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

        temp=""

        for char in analyze:
            if char not in punctuations:
                temp=temp+char

        analyze=temp
        


    if fullcaps == "on":
        purpose.append("Converted to UPPERCASE")

        temp=""

        for char in analyze:
            temp=temp+char.upper()

        analyze=temp
    if newlineremover=="on":
        purpose.append("Removed New Lines")
        temp=""
        for char in analyze:
            if char != "\n":
                temp = temp+char
        analyze=temp
    if spaceremover=="on":
        purpose.append("Removed Extra Spaces")
        temp=""
        for char in analyze:
            if char != " ":
                temp=temp+char
        analyze=temp
    if charcount=="on":
        purpose.append("Charcter Count")
        count=len(analyze)
        analyze+=f"\nTotal Characters: {count}"

    if not purpose:
        purpose.append("No Operation Selected")
    final_purpose=", ".join(purpose)

    params={
        'purpose':purpose,
        'analyzed_text': analyze
    }

    return render(request,'analyze.html',params)


def capitalize(request):
    return HttpResponse('''
        <h2>Capitalize First</h2>
        <button onclick="history.back()">Go Back</button>
    ''')

def newlineremove(request):
    return HttpResponse('''
        <h2>New Line Remove</h2>
        <button onclick="history.back()">Go Back</button>
    ''')

def spaceremover(request):
    return HttpResponse('''
        <h2>Space Remover</h2>
        <button onclick="history.back()">Go Back</button>
    ''')

def charcount(request):
    return HttpResponse('''
        <h2>Char Count</h2>
        <button onclick="history.back()">Go Back</button>
    ''')
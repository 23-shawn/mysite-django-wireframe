from django.shortcuts import render

def report_fault(request):
    return render(request, "reports/report_fault.html")

def track_fault(request):
    return render(request, "reports/track_fault.html")
from django.shortcuts import render, redirect, redirect
import random

def submit_report(request):
    if request.method == 'POST':
        # Create report dict
        report = {
            'reference_number': f'CR-{random.randint(1000, 9999)}',
            'category': request.POST.get('category'),
            'description': request.POST.get('description'),
            'location': request.POST.get('location'),
            'status': 'pending',
            'date_submitted': '2026-04-02'
        }
        
        # Store in session
        reports = request.session.get('reports', [])
        reports.append(report)
        request.session['reports'] = reports
        
        return redirect('dashboard')
    return render(request, 'reports/submit_report.html')

from django.shortcuts import render

def dashboard(request):
    # Get user-submitted reports from session
    user_reports = request.session.get('reports', [])
    
    # Sample data for demonstration
    sample_reports = [
        {
            'reference_number': 'CR-1234',
            'category': 'Water',
            'description': 'Burst pipe on Main Street causing flooding',
            'location': '123 Main Street',
            'status': 'pending',
            'date_submitted': '2026-04-01'
        },
        {
            'reference_number': 'CR-5678',
            'category': 'Electricity',
            'description': 'Street light not working',
            'location': '456 Oak Avenue',
            'status': 'in_progress',
            'date_submitted': '2026-03-30'
        },
        {
            'reference_number': 'CR-9012',
            'category': 'Roads',
            'description': 'Large pothole blocking traffic',
            'location': '789 Pine Road',
            'status': 'resolved',
            'date_submitted': '2026-03-25'
        }
    ]
    
    # Combine user reports with sample data
    all_reports = user_reports + sample_reports
    
    return render(request, 'tracker/dashboard.html', {'reports': all_reports})

def home(request):
    return render(request, 'home.html')

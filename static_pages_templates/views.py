from django.shortcuts import render
from django.contrib.auth.decorators import login_required 

def home(request):
    ctx = {
        'site_title': "Najme's Dev Studio",
        'is_active': True,
        'page_id': 101
    }
    return render(request, 'static_pages_templates/home.html', ctx)

@login_required
def about(request):
    ctx = {
        'mixed_list': ["Django", 3.14, 2026, "DaisyUI", False, "Template-Master"]
    }
    return render(request, 'static_pages_templates/about.html', ctx)

@login_required
def services(request):
    ctx = {
        'services_dict': {
            'Web_Design': 'Professional',
            'Cloud_Hosting': 'Available',
            'Support_Hours': 24,
            'Security': 'SSL Plus',
            'Update_Status': 'Latest'
        }
    }
    return render(request, 'static_pages_templates/services.html', ctx)

@login_required
def contact(request):
    return render(request, 'static_pages_templates/contact.html')
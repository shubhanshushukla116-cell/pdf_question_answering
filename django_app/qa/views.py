
from django.shortcuts import render
import requests


# Home page
def home(request):
    return render(request, 'qa/home.html')


# Upload PDF
def upload_pdf(request):

    if request.method == 'POST':

        pdf_file = request.FILES.get('pdf_file')

        if not pdf_file:
            return render(request, 'qa/home.html', {
                'error': 'Please select a PDF file.'
            })

        try:
            files = {
                'file': (
                    pdf_file.name,
                    pdf_file,
                    pdf_file.content_type
                )
            }

            response = requests.post(
                'http://127.0.0.1:8001/upload-pdf',
                files=files,
                timeout=60
            )

            result = response.json()

            if response.status_code == 200 and 'filename' in result:
                return render(request, 'qa/home.html', {
                    'success': result['message'],
                    'filename': result['filename']
                })

            return render(request, 'qa/home.html', {
                'error': result.get('error', 'PDF upload failed.')
            })

        except requests.exceptions.RequestException:
            return render(request, 'qa/home.html', {
                'error': 'Unable to connect to FastAPI.'
            })

    return render(request, 'qa/home.html')


# Ask question
def ask_question(request):

    if request.method == 'POST':

        question = request.POST.get('question', '').strip()

        if not question:
            return render(request, 'qa/home.html', {
                'error': 'Please enter a question.'
            })

        try:
            response = requests.post(
                'http://127.0.0.1:8001/ask-question',
                json={'question': question},
                timeout=60
            )

            result = response.json()

            return render(request, 'qa/home.html', {
    'question': question,
    'answer': result.get('answer', 'No answer found.'),
    'similarity_score': result.get('similarity_score')

            })

        except requests.exceptions.RequestException:
            return render(request, 'qa/home.html', {
                'error': 'Unable to connect to FastAPI.'
            })

    return render(request, 'qa/home.html')

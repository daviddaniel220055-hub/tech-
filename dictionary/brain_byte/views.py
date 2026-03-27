from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.template import loader
from .models import DictionaryEntry, Search
from django.shortcuts import render, get_object_or_404
from .models import Quiz, Question


import random

# Add this import at the top if not already there
from .models import Quiz, Question, Choice

from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import DictionaryEntry, Search, Quiz, Question, Choice
import random

def homeview(request):
    # Get quiz question
    quiz = Quiz.objects.filter(questions__isnull=False).first()
    
    if quiz:
        question = quiz.questions.order_by('?').first()
    else:
        question = None
    
    # Get recently added terms (last 10 entries)
    recently_added = DictionaryEntry.objects.all().order_by('-id')[:10]
    
    # For "Most Popular Terms", we'll simulate popularity by using random selection
    # In a real app, you'd have a popularity field. For now, we'll get random terms
    all_terms = DictionaryEntry.objects.all()
    popular_terms = []
    
    if all_terms.count() >= 10:
        # Get random unique terms
        popular_terms = random.sample(list(all_terms), min(10, all_terms.count()))
    else:
        popular_terms = list(all_terms)
    
    # If we don't have enough terms in database, use default ones
    if not recently_added:
        recently_added = []
    
    if not popular_terms:
        popular_terms = []
    
    return render(request, 'home.html', {
        'question': question,
        'recently_added': recently_added,
        'popular_terms': popular_terms
    })

from django.shortcuts import render
from brain_byte.models import DictionaryEntry  
def search_view(request):
    query = request.GET.get("q")
    search_list = []

    if query:
        search_list = DictionaryEntry.objects.filter(word__icontains=query)  

    return render(request, "search.html", {
        "search_list": search_list
    })
    

def help_center(request):
    template = loader.get_template('help.html')
    return HttpResponse(template.render())



def terms_view(request):
    return render(request, 'terms.html')


from django.shortcuts import render

def internet_terms(request):
    return render(request, "terms\internal_terms.html")


def hardware_terms(request):
    return render(request, "terms\hardware_terms.html")


def software_terms(request):
    return render(request, "terms\software_terms.html")

def technical_terms(request):
    return render(request, "terms/technical_terms.html")


def fileformats_terms(request):
    return render(request, "terms/fileformats_terms.html")


def bitbytes_terms(request):
    return render(request, "terms/bitbytes_terms.html")

def techacronyms_terms(request):
    return render(request, "terms/techacronyms_terms.html")

def harsh(request):
    return render(request, "terms/harsh.html")

def A (request):
    return render(request, "terms/A.html")

def B (request):
    return render(request, "terms/B.html")

def C (request):
    return render(request, "terms/C.html")

def D (request):
    return render(request, "terms/D.html")

def E (request):
    return render(request, "terms/E.html")

def F (request):
    return render(request,"terms/F.html")


def G (request):
    return render(request,"terms/G.html")


def H (request):
    return render(request,"terms/H.html")


def letter_i(request):
    return render(request, "terms/i.html")

def letter_j(request):
    return render(request, "terms/j.html")

def letter_k(request):
    return render(request, "terms/k.html")

def letter_l(request):
    return render(request, "terms/l.html")

def letter_m(request):
    return render(request, "terms/m.html")

def letter_n(request):
    return render(request, "terms/n.html")

def letter_o(request):
    return render(request, "terms/o.html")

def letter_p(request):
    return render(request, "terms/p.html")

def letter_q(request):
    return render(request, "terms/q.html")

def letter_r(request):
    return render(request, "terms/r.html")

def letter_s(request):
    return render(request, "terms/s.html")

def letter_t(request):
    return render(request, "terms/t.html")

def letter_u(request):
    return render(request, "terms/u.html")


def letter_v(request):
    return render(request, "terms/v.html")

def letter_w(request):
    return render(request, "terms/w.html")

def letter_x(request):
    return render(request, "terms/x.html")

def letter_y(request):
    return render(request, "terms/y.html")

def letter_z(request):
    return render(request, "terms/z.html")


def view1(request):
    return render(request, "terms/1.html")

def view2(request):
    return render(request, "terms/2.html")

def view3(request):
    return render(request, "terms/3.html")

def view4(request):
    return render(request, "terms/4.html")

def view5(request):
    return render(request, "terms/5.html")

def view6(request):
    return render(request, "terms/6.html")

def view7(request):
    return render(request, "terms/7.html")

def view8(request):
    return render(request, "terms/8.html")

def view9(request):
    return render(request, "terms/9.html")

def view10(request):
    return render(request, "terms/10.html")

def advance(request):
    return render(request, "advance_search.html")

def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz.html', {'quizzes': quizzes})


def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz.html', {'quizzes': quizzes})

def quiz_detail(request, id):
    quiz = Quiz.objects.get(id=id)
    return render(request, 'quiz_detail.html', {'quiz': quiz})



def quiz_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.all().order_by('id')

    if request.method == "POST":
        current_index = int(request.POST.get("current_index", 0))
        score = int(request.POST.get("score", 0))
        question_id = int(request.POST.get("question_id"))
        selected_choice_id = request.POST.get(str(question_id))

        question = get_object_or_404(Question, id=question_id)

        if selected_choice_id and int(selected_choice_id) == question.correct_answer_id:
            score += 1

        current_index += 1

        if current_index >= questions.count():
            percentage = int((score / questions.count()) * 100)
            if percentage >= 80:
                message = "Excellent! 🎉 You're a tech wizard!"
            elif percentage >= 50:
                message = "Good job! Keep practicing."
            else:
                message = "Don't worry! Try again to improve your score."

            return render(request, "result.html", {
                "score": score,
                "total": questions.count(),
                "percentage": percentage,
                "message": message
            })
        else:
            question = questions[current_index]
            return render(request, "quiz.html", {
                "question": question,
                "current_index": current_index,
                "score": score,
                "quiz": quiz,
                "quizzes": Quiz.objects.all()
            })

    else:
        question = questions.first()
        return render(request, "quiz.html", {
            "question": question,
            "current_index": 0,
            "score": 0,
            "quiz": quiz,
            "quizzes": Quiz.objects.all()
        })






def home_quiz_view(request):
    quiz = Quiz.objects.filter(title="Web Development Basics").first()
    if not quiz:
        return render(request, "home.html", {"error": "No quiz found!"})

    question = quiz.questions.first()
    if not question:
        return render(request, "home.html", {"error": "No question available."})

    if request.method == "POST":
        selected_value = request.POST.get("answer")
        correct_choice = question.choices.filter(is_correct=True).first()

        score = 1 if correct_choice.letter == selected_value else 0
        total = 1
        percentage = score / total * 100

        return render(request, "result.html", {
            "score": score,
            "total": total,
            "percentage": int(percentage)
        })

    return render(request, "home.html", {
        "question": question
    })




def check_answer(request):
    if request.method == "POST":
        question_id = request.POST.get('question_id')
        selected_letter = request.POST.get('answer')
        question = get_object_or_404(Question, id=question_id)
        
        # Get the correct choice
        correct_choice = question.choices.filter(is_correct=True).first()
        
        if correct_choice and selected_letter == correct_choice.letter:
            score = 1
            message = "Correct! 🎉 Great job!"
            percentage = 100
        else:
            score = 0
            correct_answer = f"{correct_choice.letter}: {correct_choice.text}" if correct_choice else "unknown"
            message = f"Wrong! The correct answer was {correct_answer}."
            percentage = 0

        context = {
            'score': score,
            'total': 1,
            'percentage': percentage,
            'message': message
        }

        return render(request, 'result.html', context)
    else:
        return redirect('home')
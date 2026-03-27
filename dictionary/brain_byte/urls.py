from django.urls import path
from . import views

urlpatterns = [
    path('', views.homeview, name='home'),
    path('search/', views.search_view, name='search_results'),
    path('help/', views.help_center, name='help_center'),
    path('terms/', views.terms_view, name='terms'),
    path('internet-terms/', views.internet_terms, name='internet_terms'),
    path('hardware-terms/', views.hardware_terms, name='hardware_terms'),
    path('software-terms/', views.software_terms, name='software_terms'),
    path('file-formats/', views.fileformats_terms, name='fileformats_terms'),
    path('technical-terms/', views.technical_terms, name='technical_terms'),
    path('bitbytes-terms/', views.bitbytes_terms, name='bitbytes_terms'),
    path('techacronyms-terms/', views.techacronyms_terms, name='techacronyms_terms'),
    path('harsh-terms/', views.harsh, name='harsh'),
    path('A-terms/', views.A, name='A'),
    path('B-terms/', views.B, name='B'),
    path('C-terms/', views.C, name='C'),
    path('D-terms/', views.D, name='D'),
    path('E-terms/',views.E,name='E'),
    path('F-terms/',views.F,name='F'),
    path('G-terms/',views.G,name='G'),
    path('H-term/',views.H,name='H'),
    path("i/", views.letter_i, name="i"),
    path("j/", views.letter_j, name="j"),
    path("k/", views.letter_k, name="k"),
    path("l/", views.letter_l, name="l"),
    path("m/", views.letter_m, name="m"),
    path("n/", views.letter_n, name="n"),
    path("o/", views.letter_o, name="o"),
    path("p/", views.letter_p, name="p"),
    path("q/", views.letter_q, name="q"),
    path("r/", views.letter_r, name="r"),
    path("s/", views.letter_s, name="s"),
    path("t/", views.letter_t, name="t"),
    path("u/", views.letter_u, name="u"),
    path("v/", views.letter_v, name="v"),
    path("w/", views.letter_w, name="w"),
    path("x/", views.letter_x, name="x"),
    path("y/", views.letter_y, name="y"),
    path("z/", views.letter_z, name="z"),
     path('1/', views.view1, name='1'),
    path('2/', views.view2, name='2'),
    path('3/', views.view3, name='3'),
    path('4/', views.view4, name='4'),
    path('5/', views.view5, name='5'),
    path('6/', views.view6, name='6'),
    path('7/', views.view7, name='7'),
    path('8/', views.view8, name='8'),
    path('9/', views.view9, name='9'),
    path('10/', views.view10, name='10'),
    path('advance-search/', views.advance, name='advance_search'),
   path('quiz/', views.quiz_list, name='quiz_list'),                
   path('quiz/<int:quiz_id>/', views.quiz_view, name='quiz_detail'), 
    path('quiz/<int:id>/', views.quiz_detail, name='quiz'),
    path("check-answer/", views.check_answer, name="check_answer"),
]















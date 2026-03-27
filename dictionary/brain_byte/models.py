from django.db import models


class DictionaryEntry(models.Model):
    word = models.CharField(max_length=100, unique=True)
    meaning = models.TextField()
    example = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.word


class Search(models.Model): 
    title = models.CharField(max_length=200)
    definition = models.TextField()
    components = models.TextField(blank=True)
    properties = models.TextField(blank=True)
    example = models.TextField(blank=True)

    def __str__(self):
        return self.title
    


from django.db import models

from django.db import models

from django.db import models

class Quiz(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title


class Question(models.Model):
    quiz = models.ForeignKey(Quiz, related_name="questions", on_delete=models.CASCADE)
    question = models.TextField()

    def __str__(self):
        return self.question


class Choice(models.Model):
    question = models.ForeignKey(Question, related_name="choices", on_delete=models.CASCADE)
    text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)
    letter = models.CharField(max_length=1)

    def __str__(self):
        return f"{self.letter}: {self.text}"
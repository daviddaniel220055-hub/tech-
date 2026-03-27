from django.contrib import admin

from django.contrib import admin
from .models import DictionaryEntry, Search


class DictionaryEntryAdmin(admin.ModelAdmin):
    list_display = ("word", "meaning")
    search_fields = ("word", "meaning")


class SearchAdmin(admin.ModelAdmin):
    list_display = ("title", "definition")
    search_fields = ("title", "definition")


admin.site.register(DictionaryEntry, DictionaryEntryAdmin)
admin.site.register(Search, SearchAdmin)



from django.contrib import admin
from .models import Quiz, Question, Choice

admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(Choice)

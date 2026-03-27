from django import template

register = template.Library()

@register.filter
def to_letter(value):
    try:
        return chr(64 + int(value))
    except:
        return ''
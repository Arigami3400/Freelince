from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin, TranslationTabularInline



class OfferInline(admin.TabularInline):
    model = Offer
    extra = 1





@admin.register(Project)
class ProductAdmin(TranslationAdmin):
    inlines = (OfferInline,)
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

admin.site.register(User)
admin.site.register(Skill)
admin.site.register(Network)
admin.site.register(Category)
admin.site.register(Review)


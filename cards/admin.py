from django.contrib import admin
from .models import Card
from .utils import format_card, format_phone


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):

    list_display = ("card_number", "expire", "phone", "status", "balance")
    list_filter = ("status", "expire", "phone", "balance")
    search_fields = ("card_number", "phone")

    def save_model(self, request, obj, form, change):
        obj.card_number = format_card(obj.card_number)
        obj.phone = format_phone(obj.phone)
        super().save_model(request, obj, form, change)



import pandas as pd
from django.urls import path
from django.shortcuts import render, redirect
from django.contrib import messages
from django import forms
from .utils import format_card, format_phone

class ExcelUploadForm(forms.Form):
    file = forms.FileField()


class CardsAdmin(admin.ModelAdmin):
    list_display = ("card_number", "expire", "phone", "status", "balance")
    list_filter = ("status", "expire", "phone", "balance")

    change_list_template = "admin/cards_import.html"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('import-excel/', self.import_excel)
        ]
        return custom_urls + urls

    def import_excel(self, request):
        if request.method == "POST":
            form = ExcelUploadForm(request.POST, request.FILES)
            if form.is_valid():
                file = request.FILES["file"]
                df = pd.read_excel(file)

                for index, row in df.iterrows():
                    try:
                        Card.objects.create(
                            card_number=format_card(str(row['card_number'])),
                            expire=row['expire'],
                            phone=format_phone(str(row['phone'])),
                            status=row['status'],
                            balance=row['balance']
                        )
                    except Exception as e:
                        messages.error(request, f"Row {index} error: {e}")

                messages.success(request, "Excel imported successfully")
                return redirect("..")
        else:
            form = ExcelUploadForm()

        return render(request, "admin/import_form.html", {"form": form})


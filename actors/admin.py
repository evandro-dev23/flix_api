from django.contrib import admin
from actors.models import Actor


# admin.register + model
@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'birthday', 'nationality')  # Listar os campos(COLUNAS) do MODEL/APP

from django.db import models

# Nas tuplas os itens não pode ser repetir
NATIONALITY_CHOICES = (
    ('USA', 'Estados Unidos'),
    ('BRAZIL', 'Brasil'),
)


class Actor(models.Model):
    name = models.CharField(max_length=200)
    birthday = models.DateField(null=True, blank=True)  # Se não explicitar null e/ou blank, o campo será obrigatório.
    nationality = models.CharField(
        max_length=100,
        choices=NATIONALITY_CHOICES,
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.name

from django.db import models
from django.conf import settings


class Project(models.Model):
    """
    Modelo que representa un proyecto.
    Cada proyecto pertenece a un usuario (dueño/creador).
    """
    name = models.CharField(max_length=200, verbose_name="Nombre del proyecto")
    description = models.TextField(blank=True, null=True, verbose_name="Descripción")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_projects',
        verbose_name="Propietario"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Fecha de actualización")

    class Meta:
        verbose_name = "Proyecto"
        verbose_name_plural = "Proyectos"
        ordering = ['-created_at']

    def __str__(self):
        return self.name

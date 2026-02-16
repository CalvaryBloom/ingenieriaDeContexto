from django.db import models
from django.conf import settings


class Task(models.Model):
    """
    Modelo que representa una tarea.
    Cada tarea pertenece a un proyecto y está asignada a un usuario.
    """
    title = models.CharField(max_length=200, verbose_name="Título")
    description = models.TextField(blank=True, null=True, verbose_name="Descripción")
    completed = models.BooleanField(default=False, verbose_name="Completada")
    project = models.ForeignKey(
        'projects.Project',
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name="Proyecto"
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='assigned_tasks',
        verbose_name="Asignada a"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    due_date = models.DateTimeField(blank=True, null=True, verbose_name="Fecha límite")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Fecha de actualización")

    class Meta:
        verbose_name = "Tarea"
        verbose_name_plural = "Tareas"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

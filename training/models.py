from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinLengthValidator, MaxLengthValidator

# Create your models here.

class Book(models.Model):
    name = models.CharField(_("Name"), max_length=50)
    publisher = models.CharField(_("Publisher"), max_length=50)
    price = models.FloatField(_("price"))
    title = models.TextField(_("Title"), null=True, blank=True)
    subtitle = models.TextField(_("Subtitle"), null=True, blank=True)
    isbn = models.CharField(_("ISBN"), max_length=13, validators=[MinLengthValidator(10), MaxLengthValidator(13)], null=True, blank=True)
    description = models.TextField(_("Description"), null=True, blank=True)
    
    class Meta:
        db_table = "book"
        verbose_name = "Book"
        verbose_name_plural = "Books"
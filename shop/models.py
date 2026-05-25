from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Product(models.Model):
	name = models.CharField(max_length=200)
	slug = models.SlugField(unique=True, blank=True)
	description = models.TextField()
	price = models.DecimalField(max_digits=10, decimal_places=2)
	stock = models.PositiveIntegerField(default=0)
	is_active = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['name']

	def __str__(self):
		return self.name

	def save(self, *args, **kwargs):
		if not self.slug:
			self.slug = slugify(self.name)
		super().save(*args, **kwargs)


class Order(models.Model):
	class Status(models.TextChoices):
		PENDING = 'pending', 'Pending'
		PAID = 'paid', 'Paid'
		PROCESSING = 'processing', 'Processing'
		COMPLETED = 'completed', 'Completed'

	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
	full_name = models.CharField(max_length=200)
	email = models.EmailField()
	phone = models.CharField(max_length=20)
	address = models.TextField()
	city = models.CharField(max_length=120)
	postal_code = models.CharField(max_length=20)
	total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-created_at']

	def __str__(self):
		return f'Order #{self.id} - {self.user.username}'


class OrderItem(models.Model):
	order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
	product = models.ForeignKey(Product, on_delete=models.PROTECT)
	quantity = models.PositiveIntegerField()
	unit_price = models.DecimalField(max_digits=10, decimal_places=2)

	@property
	def line_total(self):
		return self.quantity * self.unit_price

	def __str__(self):
		return f'{self.product.name} x {self.quantity}'

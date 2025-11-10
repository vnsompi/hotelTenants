# hotelTenants

🏢 Exercice 1 — Application de gestion de réservations d’hôtels (multi-tenant)
🎯 Objectif

Chaque hôtel est un tenant avec sa propre base de données (chambres, clients, réservations).
L’API permet à chaque hôtel de gérer ses réservations sans voir celles d’un autre.

🔧 Étapes

Configurer le système tenant

Installe django-tenants :

pip install django-tenants djangorestframework


Configure dans settings.py :

SHARED_APPS = ['django_tenants', 'customers']
TENANT_APPS = ['hotel', 'rest_framework']
TENANT_MODEL = "customers.Client"
TENANT_DOMAIN_MODEL = "customers.Domain"


Ajoute TenantMiddleware dans MIDDLEWARE.

Créer l’app customers

Modèle tenant :

class Client(TenantMixin):
    name = models.CharField(max_length=100)
    created_on = models.DateField(auto_now_add=True)

class Domain(DomainMixin):
    pass


Créer l’app hotel

Modèles :

class Room(models.Model):
    number = models.CharField(max_length=10)
    type = models.CharField(max_length=50)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)

class Booking(models.Model):
    guest_name = models.CharField(max_length=100)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)


Serializers & Views

CRUD pour Room et Booking.

ViewSet Booking :

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


Routing

router = routers.DefaultRouter()
router.register(r'rooms', RoomViewSet)
router.register(r'bookings', BookingViewSet)


Tester isolation

Crée deux tenants : hotel1.example.com et hotel2.example.com.

Les réservations créées dans un hôtel ne doivent pas apparaître dans l’autre.

💡 Explication

Chaque hôtel possède son propre schema PostgreSQL, donc ses chambres et réservations sont physiquement séparées.
Cela garantit sécurité et isolation complète des données.

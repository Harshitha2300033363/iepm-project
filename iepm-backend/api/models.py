from django.db import models

class Asset(models.Model):
    name = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField()
    criticality = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Vulnerability(models.Model):
    cve_id = models.CharField(max_length=50)
    severity = models.CharField(max_length=20)
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return self.cve_id
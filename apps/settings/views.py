from django.shortcuts import render
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView

from apps.settings.models import Category, Models
from apps.settings.serializers import CategorySerializer, ModelsSerializers

class CategoryAPIView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class CategoryCreateAPIView(CreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class CategoryRetrieveAPIView(RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = "id"

class CategoryUpdateAPIView(UpdateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = "id"

class CategoryDeleteAPIView(DestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = "id"

class ModelsAPIView(ListAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerializers


class ModelsCreateAPIView(CreateAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerializers

class ModelsRetrieveAPIView(RetrieveAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerializers
    lookup_field = "id"

class ModelsUpdateAPIView(UpdateAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerializers
    lookup_field = "id"

class ModelsDeleteAPIView(DestroyAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerializers
    lookup_field = "id"
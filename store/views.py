import django_filters
from django.utils.decorators import method_decorator
from drf_yasg.utils import swagger_auto_schema
from rest_framework.generics import ListAPIView, CreateAPIView, DestroyAPIView, RetrieveAPIView, UpdateAPIView
from rest_framework.response import Response
from rest_framework import status

from .filters import NetworkNodeFilter
from .models import NetworkNode, Product
from .serializers import NetworkNodeSerializer, NetworkNodeUpdateSerializer, ProductSerializer, ProductCreateSerializer


@method_decorator(
    name="get",
    decorator=swagger_auto_schema(
        operation_summary="Список продуктов",
        operation_description="Получение списка всех продуктов.",
    ),
)
class ProductListAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


@method_decorator(
    name="post",
    decorator=swagger_auto_schema(
        operation_summary="Создание продукта",
        operation_description="Создание нового продукта. Дополнительно необходимо передать id звена сети, "
                              "к которому будет относиться продукт.",
    ),
)
class ProductCreateAPIView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializer


@method_decorator(
    name="get",
    decorator=swagger_auto_schema(
        operation_summary="Просмотр продукта",
        operation_description="Просмотр детальной информации о продукте.",
    ),
)
class ProductRetrieveAPIView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


@method_decorator(
    name="patch",
    decorator=swagger_auto_schema(
        operation_summary="Частичное редактирование продукта",
        operation_description="Частичное редактирование информации о продукте.",
    ),
)
@method_decorator(
    name="put",
    decorator=swagger_auto_schema(
        operation_summary="Редактирование продукта",
        operation_description="Редактирование информации о продукте.",
    ),
)
class ProductUpdateAPIView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


@method_decorator(
    name="delete",
    decorator=swagger_auto_schema(
        operation_summary="Удаление продукта",
        operation_description="Удаление продукта из базы данных.",
    ),
)
class ProductDestroyAPIView(DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


@method_decorator(
    name="get",
    decorator=swagger_auto_schema(
        operation_summary="Список звеньев сети",
        operation_description="Получение списка всех звеньев сети. Реализована фильтрация по странам.",
    ),
)
class NetworkNodeListAPIView(ListAPIView):
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer
    filter_backends = [django_filters.rest_framework.DjangoFilterBackend]
    filterset_class = NetworkNodeFilter


@method_decorator(
    name="post",
    decorator=swagger_auto_schema(
        operation_summary="Создание звена сети",
        operation_description="Создание нового звена сети. Необходимо указывать контактные данные звена сети. "
                              "Дополнительно можно создать продукты.",
    ),
)
class NetworkNodeCreateAPIView(CreateAPIView):
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer


@method_decorator(
    name="get",
    decorator=swagger_auto_schema(
        operation_summary="Просмотр звена сети",
        operation_description="Просмотр детальной информации о звене сети.",
    ),
)
class NetworkNodeRetrieveAPIView(RetrieveAPIView):
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer


@method_decorator(
    name="patch",
    decorator=swagger_auto_schema(
        operation_summary="Частичное редактирование звена сети",
        operation_description="Частичное редактирование информации о звене сети. Запрещено изменение информации о "
                              "задолженности перед поставщиком, а также о созданных продуктах.",
    ),
)
@method_decorator(
    name="put",
    decorator=swagger_auto_schema(
        operation_summary="Редактирование звена сети",
        operation_description="Редактирование информации о звене сети.  Запрещено изменение информации о "
                              "задолженности перед поставщиком, а также о созданных продуктах.",
    ),
)
class NetworkNodeUpdateAPIView(UpdateAPIView):
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeUpdateSerializer


@method_decorator(
    name="delete",
    decorator=swagger_auto_schema(
        operation_summary="Удаление звена сети",
        operation_description="Удаление звена сети из базы данных.",
    ),
)
class NetworkNodeDestroyAPIView(DestroyAPIView):
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        instance.contacts.delete()
        instance.products.all().delete()
        self.perform_destroy(instance)

        return Response(status=status.HTTP_204_NO_CONTENT)

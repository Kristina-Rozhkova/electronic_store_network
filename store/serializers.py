from rest_framework import serializers
from .models import NetworkNode, Contact,  Product


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class ProductCreateSerializer(serializers.ModelSerializer):
    network_node_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Product
        fields = ('id', 'name', 'model', 'launch_date', 'network_node_id')

    def create(self, validated_data):
        network_node_id = validated_data.pop('network_node_id')
        product = Product.objects.create(**validated_data)
        try:
            network_node = NetworkNode.objects.get(id=network_node_id)
            network_node.products.add(product)
            network_node.save()
        except NetworkNode.DoesNotExist:
            raise serializers.ValidationError("Такого продавца в базе нет.")
        return product


class NetworkNodeSerializer(serializers.ModelSerializer):
    contacts = ContactSerializer()
    products = ProductSerializer(many=True)

    class Meta:
        model = NetworkNode
        fields = '__all__'

    def create(self, validated_data):
        products_data = validated_data.pop('products')
        contacts_data = validated_data.pop('contacts')

        contact = Contact.objects.create(**contacts_data)
        network_node = NetworkNode.objects.create(contacts=contact, **validated_data)

        for product_data in products_data:
            product, _ = Product.objects.get_or_create(**product_data)
            network_node.products.add(product)

        return network_node


class NetworkNodeUpdateSerializer(serializers.ModelSerializer):
    contacts = ContactSerializer(required=False)
    products = ProductSerializer(many=True, required=False)

    class Meta:
        model = NetworkNode
        fields = '__all__'
        extra_kwargs = {
            'debt': {'read_only': True},
            'products': {'read_only': True}
        }

    def update(self, instance, validated_data):
        if 'products' in validated_data:
            raise serializers.ValidationError(
                {"products": "Нельзя изменить информацию о продуктах в данном разделе."}
            )
        if 'contacts' in validated_data:
            contact_data = validated_data.pop('contacts')
            contact_serializer = ContactSerializer(
                instance.contacts,
                data=contact_data,
                partial=True
            )
            contact_serializer.is_valid(raise_exception=True)
            contact_serializer.save()

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()
        return instance

from datetime import datetime

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from store.models import NetworkNode, Contact, Product
from users.models import User
from .test_data import network_node_create_data, network_node_update_data, product_create_data


class ProductTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(email="admin@mail.ru", is_staff=True)
        self.client.force_authenticate(user=self.user)

        self.samsung_contact = Contact.objects.create(
            email="samsung@mail.ru",
            country="Китай",
            city="Гонконг",
            street="Синг Ву",
            home_number="69B"
        )
        self.samsung = NetworkNode.objects.create(name="Samsung", node_type="factory", contacts=self.samsung_contact)

    def test_product_create(self):
        """Тестирование создания продукта"""
        data = product_create_data(self.samsung.pk)

        url = reverse("store:product_create")
        response = self.client.post(url, data, format='json')
        product_data = Product.objects.all()
        samsung_data = NetworkNode.objects.get(id=self.samsung.pk)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(product_data.values().count(), 1)
        self.assertEqual(product_data.values()[0]['name'], 'Стиральная машина')

        self.assertEqual(samsung_data.products.count(), 1)
        self.assertIn(product_data.first(), samsung_data.products.all())

    def test_product_create_error(self):
        """Тестирование выброса ошибки DoesNotExist при создании продукта."""
        data = product_create_data(53)

        url = reverse("store:product_create")
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.json()[0], 'Такого продавца в базе нет.')


class NetworkNodeTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(email="admin@mail.ru", is_staff=True)
        self.client.force_authenticate(user=self.user)
        self.user2 = User.objects.create(email="admin2@mail.ru")

        self.samsung_contact = Contact.objects.create(
            email="samsung@mail.ru",
            country="Китай",
            city="Гонконг",
            street="Синг Ву",
            home_number="69B"
        )
        self.samsung = NetworkNode.objects.create(name="Samsung", node_type="factory", contacts=self.samsung_contact)

        self.dns_contact = Contact.objects.create(
            email="dns@mail.ru",
            country="Россия",
            city="Воронеж",
            street="Острогожская",
            home_number="166б"
        )
        self.dns = NetworkNode.objects.create(
            name="DNS",
            node_type="retail",
            supplier=self.samsung,
            contacts=self.dns_contact,
        )
        self.dns_product = Product.objects.create(
            name="Часы",
            model="Galaxy Watch8 Classic",
            launch_date="2024-08-09"
        )
        self.dns.products.add(self.dns_product)


    def test_network_node_create(self):
        """Тестирование создания звена сети."""
        data = network_node_create_data(supplier_id=self.samsung.pk)

        url = reverse("store:network_nodes_create")
        response = self.client.post(url, data, format='json')

        product_data = Product.objects.get(id=response.json()['products'][0]['id'])
        str_view_product_data = f"Продукт: ТелефонМодель: Samsung Galaxy A51Дата выхода: {datetime.today().strftime("%Y-%m-%d")}"

        network_node_data = NetworkNode.objects.get(id=response.json()['id'])
        str_view_network_node_data = "Эльдорадо - retailКонтакты: Email: eldorado@mail.ruСтрана: РоссияГород: Москва"

        contact_data = Contact.objects.get(id=response.json()['contacts']['id'])
        str_view_contact_data = "Email: eldorado@mail.ruСтрана: РоссияГород: Москва"

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.json()["name"], data["name"])
        self.assertEqual(str(network_node_data).replace("\n", ""), str_view_network_node_data)
        self.assertEqual(str(product_data).replace("\n", ""), str_view_product_data)
        self.assertEqual(str(contact_data).replace("\n", ""), str_view_contact_data)

    def test_network_node_list(self):
        """Тестирование получения списка звеньев сети."""
        url = reverse("store:network_nodes_list")
        response = self.client.get(url, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 2)
        self.assertEqual(response.json()[0]['name'], self.samsung.name)
        self.assertEqual(str(response.json()[0]['contacts']['country']), self.samsung_contact.country)
        self.assertEqual(response.json()[0]['contacts']['country'], self.samsung.contacts.country)

    def test_network_node_list_filter(self):
        """Тестирование получения списка звеньев сети с применением фильтра."""
        url = reverse("store:network_nodes_list")
        response = self.client.get(url, {'country': 'Китай'}, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 1)
        self.assertEqual(response.json()[0]['contacts']['country'], 'Китай')

    def test_network_node_retrieve(self):
        """Тестирование просмотра детальной информации о звене сети."""
        url = reverse("store:network_nodes_detail", args=(self.dns.pk,))
        response = self.client.get(url, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()['node_type'], self.dns.node_type)
        self.assertEqual(len(response.json()['products']), 1)
        self.assertEqual(response.json()['products'][0]['name'], self.dns_product.name)
        self.assertEqual(response.json()['contacts']['city'], self.dns_contact.city)

    def test_network_node_update(self):
        """Тестирование обновления информации о звене сети."""
        data = network_node_update_data()

        url = reverse("store:network_nodes_update", args=(self.samsung.pk,))
        response = self.client.patch(url, data=data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()['contacts']['street'], data['contacts']['street'])
        self.assertEqual(response.json()['name'], data['name'])
        self.assertIsNot(response.json()['debt'], data['debt'])

    def test_network_node_update_error(self):
        """Тестирование выброса ошибки в случае попытки изменения информации о продуктах."""
        data = network_node_update_data(products=True)

        url = reverse("store:network_nodes_update", args=(self.samsung.pk,))
        response = self.client.patch(url, data=data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.json()['products'], 'Нельзя изменить информацию о продуктах в данном разделе.')
        self.assertEqual(list(self.samsung.products.values()), [])
        self.assertEqual(self.samsung.products.count(), 0)

    def test_network_node_delete(self):
        """Тестирование удаления звена сети."""
        url = reverse("store:network_nodes_delete", args=(self.dns.pk,))
        response = self.client.delete(url, format='json')

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(len(list(NetworkNode.objects.all())), 1)
        self.assertEqual(NetworkNode.objects.first().name, "Samsung")
        self.assertEqual(Contact.objects.count(), 1)
        self.assertEqual(Product.objects.count(), 1)

    def test_permission_error_not_staff(self):
        """Тестирование доступа к API для пользователя, не являющегося сотрудником."""
        self.client.force_authenticate(user=self.user2)

        url = reverse("store:network_nodes_list")
        response = self.client.get(url, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_permission_error_unauthenticated(self):
        """Тестирование доступа к API для неавторизованного пользователя."""
        self.client.logout()

        url = reverse("store:network_nodes_list")
        response = self.client.get(url, format='json')

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

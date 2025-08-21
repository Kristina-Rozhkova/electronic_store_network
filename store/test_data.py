def network_node_create_data(supplier_id=None, **overrides):
    """Данные для создания звена сети."""
    data = {
        "contacts": {
            "email": "eldorado@mail.ru",
            "country": "Россия",
            "city": "Москва",
            "street": "Ленина",
            "home_number": "5"
        },
        "products": [
            {
                "name": "Телефон",
                "model": "Samsung Galaxy A51",
                "launch_date": "2024-05-21"
            }
        ],
        "name": "Эльдорадо",
        "node_type": "retail",
        "debt": "50000.00"
    }

    data['supplier'] = supplier_id

    data.update(overrides)
    return data


def network_node_update_data(products=False, **overrides):
    """Данные для обновления информации о звене сети."""
    data = {
        "contacts": {
            "street": "Синг Шу"
        },
        "name": "Samsung Group",
        "debt": 100000.00
    }

    if products:
        data['products'] = [
            {
                "name": "Телефон",
                "model": "Galaxy Z50"
            },
        ]

    data.update(overrides)
    return data


def product_create_data(network_node_id, **overrides):
    """Данные для создания продукта."""
    data = {
        "network_node_id": network_node_id,
        "name": "Стиральная машина",
        "model": "WW4100A"
    }
    return data

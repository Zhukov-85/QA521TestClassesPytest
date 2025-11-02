import pytest


@pytest.fixture
def sushi_data():
    menu = ['california', 'philadelphia', 'yamato']
    orders_data = [
        [menu, 'bismark', 70],
        [menu, 'california', 40],
        [menu, 'philadelphia', 110],
        [menu, 'yamato', 70]
    ]
    return orders_data

import pytest
from PIL import Image

from app import create_app


@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    app = create_app({
        'TESTING': True,
        'UPLOAD_FOLDER': str(tmp_path / 'uploads'),
    })

    yield app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def test_image(tmp_path):
    image_path = tmp_path / 'test_image.png'
    image = Image.new('RGB', (100, 100), color='red')

    for x in range(50, 100):
        for y in range(100):
            image.putpixel((x, y), (0, 0, 255))
    image.save(image_path)

    return image_path
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageChops
from werkzeug.datastructures import FileStorage

from app.services.image_service import (
    blur_image,
    save_uploaded_image,
    get_output_path
)


def test_blur_image(test_image, tmp_path):
    output_path = tmp_path / 'blurred.png'
    result = blur_image(test_image, output_path)

    assert result == output_path
    assert output_path.exists()

    with Image.open(test_image) as original, Image.open(output_path) as blurred:
        assert original.size == blurred.size
        assert ImageChops.difference(original, blurred).getbbox() is not None


def test_save_uploaded_image_successfully(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    image_data = BytesIO(b'test image content')
    uploaded_file = FileStorage(
        stream=image_data,
        filename='photo.PNG',
    )
    result = save_uploaded_image(uploaded_file)
    saved_path = Path(result)

    assert saved_path.exists()
    assert saved_path.parent == Path('uploads/original')
    assert saved_path.suffix == '.png'
    assert saved_path.read_bytes() == b'test image content'


def test_save_uploaded_image_unique_filenames(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    image_data_1 = BytesIO(b'test image 1 content')
    uploaded_file_1 = FileStorage(
        stream=image_data_1,
        filename='photo.png',
    )
    result = save_uploaded_image(uploaded_file_1)
    saved_path_1 = Path(result)

    image_data_2 = BytesIO(b'test image 2 content')
    uploaded_file_2 = FileStorage(
        stream=image_data_2,
        filename='photo.png',
    )
    result = save_uploaded_image(uploaded_file_2)
    saved_path_2 = Path(result)

    assert saved_path_1.name != saved_path_2.name
    assert saved_path_1.exists()
    assert saved_path_2.exists()
    assert saved_path_1.read_bytes() == b'test image 1 content'
    assert saved_path_2.read_bytes() == b'test image 2 content'


def test_get_output_path(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    input_path = Path('uploads/original/photo.png')
    result = get_output_path(input_path)
    expected_path = Path('uploads/processed/photo.png')

    assert result == str(expected_path)
    assert expected_path.parent.exists()
    assert expected_path.parent.is_dir()
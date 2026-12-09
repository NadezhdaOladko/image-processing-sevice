from pathlib import Path
import uuid

from PIL import Image, ImageFilter
from werkzeug.datastructures import FileStorage


def blur_image(
    input_path: str | Path,
    output_path: str | Path,
    radius: float = 5,
) -> Path:
    """Apply Gaussian blur to an image and save the result."""

    with Image.open(input_path) as image:
        blurred_image = image.filter(
            ImageFilter.GaussianBlur(radius=radius)
        )

        if Path(output_path).suffix.lower() in ('.jpg', '.jpeg'):
            blurred_image = blurred_image.convert('RGB')

        blurred_image.save(output_path)

    return Path(output_path)


def save_uploaded_image(uploaded_file: FileStorage) -> str:
    """Save the uploaded image to disc with unique id."""

    file_id = uuid.uuid4().hex
    file_extension = Path(uploaded_file.filename).suffix.lower()

    output_filename = f'{file_id}{file_extension}'
    upload_folder = Path('uploads/original')
    upload_folder.mkdir(parents=True, exist_ok=True)

    file_path = upload_folder / output_filename
    uploaded_file.save(file_path)

    return str(file_path)


def get_output_path(input_path: str | Path) -> str:
    """Form output path."""

    input_path = Path(input_path)

    output_folder = Path('uploads/processed')
    output_folder.mkdir(parents=True, exist_ok=True)

    output_path = output_folder / input_path.name

    return str(output_path)
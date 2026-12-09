from celery_app import celery
from app.services.image_service import blur_image, get_output_path


@celery.task
def blur_image_task(input_path: str) -> str:
    output_path = get_output_path(input_path)

    blur_image(
        input_path=input_path,
        output_path=output_path
    )

    return output_path
from pydantic import ValidationError

from fetcher.models import PageStatus


def validate_status():
    try:
        status = PageStatus(
            success=True,
            status_code=None,
            error="Something went wrong",
        )

        print("Valid status:", status)

    except ValidationError as error:
        print("Validation failed:")
        print(error)


if __name__ == "__main__":
    validate_status()
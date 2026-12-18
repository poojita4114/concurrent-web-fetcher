from pydantic import BaseModel, field_validator, model_validator


class PageStatus(BaseModel):
    success: bool
    status_code: int | None
    error: str | None

    @field_validator("status_code")
    @classmethod
    def validate_status_code(cls, value):
        if value is not None and not 100 <= value <= 599:
            raise ValueError("Invalid HTTP status code")
        return value

    @model_validator(mode="after")
    def validate_status(self):
        if self.success and (self.status_code is None or self.error is not None):
            raise ValueError("Successful pages need a status code and no error")

        if not self.success and not self.error:
            raise ValueError("Failed pages must include an error")

        return self


class Page(BaseModel):
    url: str
    content: str
    status: PageStatus

    @field_validator("url")
    @classmethod
    def validate_url(cls, value):
        if not value.startswith(("http://", "https://")):
            raise ValueError("URL must start with http:// or https://")
        return value
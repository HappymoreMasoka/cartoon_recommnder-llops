import traceback
from typing import Optional

class CustomException(Exception):
    """
    Wraps an original exception with a custom message and preserves traceback.
    """
    def __init__(self, message: str, original_exception: Optional[Exception] = None):
        super().__init__(message)
        self.original_exception = original_exception
        self.original_traceback = traceback.format_exc()

    def __str__(self) -> str:
        if self.original_exception:
            return f"{super().__str__()} | Original: {repr(self.original_exception)}"
        return super().__str__()

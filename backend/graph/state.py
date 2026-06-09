from typing import TypedDict, Optional

class AppState(TypedDict):
    prompt: str
    requirements: Optional[str]
    architecture: Optional[str]
    database: Optional[str]
    api: Optional[str]
    code: Optional[str]
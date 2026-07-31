from abc import ABC, abstractmethod
from app.models.company import Company


class BaseSource(ABC):

    @abstractmethod
    def search(self, query: str) -> list[Company]:
        pass
from typing import Dict, Any
from abc import ABC, abstractmethod
from typing import Dict, List, Optional

class IUriData(ABC):

    @abstractmethod
    def add_amount(self, mukesaki: str, period: str, 
                   sum_amount: int, uri_or_tax = 'uri')-> int:
        pass

    @abstractmethod
    def get_uri_infos(self)-> Dict[str, Any]:
        pass

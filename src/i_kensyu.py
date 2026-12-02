from abc import ABC, abstractmethod
from typing import Dict, List, Optional

from i_uri_data import IUriData

class IKensyu(ABC):

    @abstractmethod
    def write_amount_to_ws(self)-> None:
        pass

    @abstractmethod
    def get_uri_amounts_dic(self)-> Dict[str, Dict[str,int]]:
        pass

    @abstractmethod
    def get_uri_instances(self)-> Dict[str, List[IUriData]]:
        pass

    @abstractmethod
    def excel_save(self)-> None:
        pass

from typing import TYPE_CHECKING, Dict, List
from excel import Excel
from i_kensyu import IKensyu
from i_uri_data import IUriData

class StanKensyu(IKensyu):
    def __init__(self, 
                 uri_instances: Dict[str, List[IUriData]],
                 excel: Excel) -> None:

        self._uri_instances: Dict[str,List[IUriData]] = uri_instances
        self._excel: Excel = excel
        self._uri_amounts_dic: Dict[str, Dict[str, int]] = \
                                        self._create_uri_amounts_dic()
        #{'hadano':{'last26Deli_to_this25Deli': 0, 'this1Deli_to_this25Deli': 0,}

        self._tax_amounts_dic: Dict[str, Dict[str, int]] = \
                                        self._create_tax_amounts_dic()
        

    def _create_tax_amounts_dic(self)-> Dict[str, Dict[str,int]]:
        tax_amounts_dic: Dict[str, Dict[str,int]] = {}
        for mukesaki, instances in self._uri_instances.items():
            tax_amounts_dic[mukesaki] = {}
            self._add_instance_amount(mukesaki, instances, 
                                      tax_amounts_dic, 'tax')
        return tax_amounts_dic


    def _create_uri_amounts_dic(self)-> Dict[str, Dict[str,int]]:
        uri_amounts_dic: Dict[str, Dict[str,int]] = {}
        for mukesaki, instances in self._uri_instances.items():
            uri_amounts_dic[mukesaki] = {}
            self._add_instance_amount(mukesaki, instances, 
                                      uri_amounts_dic, 'uri')
        return uri_amounts_dic


    def write_amount_to_ws(self)-> None:
        # mukesaki,period,amountをExcelに渡してｼｰﾄに書き込んでもらう
        for mukesaki, amounts_dic in self._uri_amounts_dic.items():
            for period, amount in amounts_dic.items():
                self._excel.write_uri_mount_to_ws_stan(mukesaki, 
                                    period, amount)


        # amoutの合計を出してExcelに書き込む
        self._write_total_to_ws(self._uri_amounts_dic, 'uri')
        self._write_total_to_ws(self._tax_amounts_dic, 'tax')


    def _write_total_to_ws(self, 
                               amounts_dic_dic: Dict[str, Dict[str,int]],
                               uri_or_tax: str)-> None:
        # periodごとに合計を出してExcelに書き込む
        periods_total_dic: Dict[str, int] = {}
        for _, amounts_dic in amounts_dic_dic.items():
            for period, amount in amounts_dic.items():
                periods_total_dic[period] = \
                        periods_total_dic.get(period,0) + amount
        if uri_or_tax == 'uri':
            for period, amount in periods_total_dic.items():
                self._excel.write_uri_total_to_ws_stan(period, amount)
        elif uri_or_tax == 'tax':
            for period, amount in periods_total_dic.items():
                self._excel.write_tax_total_to_ws_stan(period, amount)
            

    def _add_instance_amount(self, mukesaki: str, 
                             instances: List[IUriData],
                             uri_amounts_dic: Dict[str, Dict[str,int]],
                             uri_or_tax: str)-> None:

        uri_amounts_dic[mukesaki]['last26Deli_to_this25Deli'] = 0
        uri_amounts_dic[mukesaki]['this1Deli_to_this25Deli'] = 0
        uri_amounts_dic[mukesaki]['this26Deli_to_thisEndDeli'] = 0
        uri_amounts_dic[mukesaki]['last26Deli_to_lastEndDeli'] = 0

        for ins in instances:
            uri_amounts_dic[mukesaki]['last26Deli_to_this25Deli'] = (
                    ins.add_amount( mukesaki, 'last26Deli_to_this25Deli', 
                    uri_amounts_dic[mukesaki]['last26Deli_to_this25Deli'], 
                                   uri_or_tax)
                    )
            uri_amounts_dic[mukesaki]['this1Deli_to_this25Deli'] = (
                    ins.add_amount( mukesaki, 'this1Deli_to_this25Deli', 
                    uri_amounts_dic[mukesaki]['this1Deli_to_this25Deli'], 
                                   uri_or_tax)
                    )
            uri_amounts_dic[mukesaki]['this26Deli_to_thisEndDeli'] = (
                    ins.add_amount( mukesaki, 'this26Deli_to_thisEndDeli', 
                    uri_amounts_dic[mukesaki]['this26Deli_to_thisEndDeli'], 
                                   uri_or_tax)
                    )
            uri_amounts_dic[mukesaki]['last26Deli_to_lastEndDeli'] = (
                    ins.add_amount( mukesaki, 'last26Deli_to_lastEndDeli', 
                    uri_amounts_dic[mukesaki]['last26Deli_to_lastEndDeli'], 
                                   uri_or_tax)
                    )


    def get_uri_amounts_dic(self)-> Dict[str, Dict[str,int]]:
        return self._uri_amounts_dic


    def get_uri_instances(self)-> Dict[str, List[IUriData]]:
        return self._uri_instances

    def excel_save(self)-> None:
        self._excel.save_file()

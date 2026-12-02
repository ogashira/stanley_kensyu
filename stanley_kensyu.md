# Stanley Kensyu

```mermaid
---
title: スタンレー検収
---
classDiagram
direction TB


class IUriData{
    <<interface>>
    + add_amount(Dict[str,Dict[str,int]]):None*
    + get_uri_infos():Dict[str,Any]*
}
class IKensyu{
    <<interface>>
    + write_amount_to_ws():None*
    + get_uri_amounts_dic():Dict[str,Dict[str,int]]*
    + excel_save():None*
}
class ToyoUri{
    - mukesaki: str
    - order_no: str
    - tokui_name: str
    - hinban: str
    - amount: int
    - deli_day: str
    - tanka: int
    - qty: int
    - ship_day: str
    + add_amount(Dict[str,Dict[str,int]]):None
    + get_uri_infos():Dict[str,Any]
}
class StanUri{
    - mukesaki: str
    - nonyu_cd: str
    - order_no: str
    - ics_no: str
    - tokui_name: str
    - hinban: str
    - amount: int
    - tax: int
    - deli_day: str
    - tanka: int
    - qty: int
    - ship_day: str
    + add_amount(Dict[str,Dict[str,int]]):None
    + get_uri_infos():Dict[str,Any]
}
class ToyoKensyu{
    - uri_instances:Dict[str,List[IUriData]]
    - uri_amounts_dic:Dict[str,Dict[str,int]]
    - excel:Excel
    + write_amount_to_ws():None
    + get_uri_amounts_dic():Dict[str,Dict[str,int]]
    + excel_save():None
    - create_uri_amounts_dic():Dict[str, Dict[str,int]]
    - write_uri_total_to_ws(amounts_dic_dic: Dict[str, Dict[str,int]]):None
    - add_instance_amount(str,List[IUriData],Dict[str, Dict[str,int]],str):None
}
class StanKensyu{
    - uri_instances:Dict[str,List[IUriData]]
    - uri_amounts_dic:Dict[str,Dict[str,int]]
    - excel:Excel
    + write_amount_to_ws():None
    + get_uri_amounts_dic():Dict[str,Dict[str,int]]
    + excel_save():None
    - create_tax_amounts_dic():Dict[str, Dict[str,int]]
    - create_uri_amounts_dic():Dict[str, Dict[str,int]]
    - write_total_to_ws(Dict[str, Dict[str,int]],str):None:
    - add_instance_amount(str,List[IUriData],Dict[str,Dict[str,int]],str):None
}
class CheckUriData{
    - toyo_kensyu:IKensyu
    - stan_kensyu:IKensyu
    - excel:Excel
    + check_uri_amounts()
    + check_uris_data()
}

IUriData <|.. ToyoUri
IUriData <|.. StanUri
ToyoKensyu ..|> IKensyu
StanKensyu ..|> IKensyu
IKensyu o-- IUriData
CheckUriData --> IKensyu
```
## check_uri_data.py cehck_uris_data()の処理の流れ
1. toyo_uri_instancesとstan_uri_instancesから、toyo_instance_list, stan_instance_listを作成する。
    - toyo_uri_instances = {'hadano':[IUriData, IUriData,...], 'hamamatsu':[IUriData,..], 'kumamoto':[]}
    - toyo_instance_list = [IUriData, IUriData, IUriData, IUriData,...]
1. toyo_instance_listとstan_instance_listを比較して、order_noが一致していたら、単価と数量を比較し、toyo_matched_insに追加する。一致していなかったら、ng_ins_pairに追加する。
    - `for stan_ins in stan_instance_list:`
    - `   for toyo_ins in toyo_instance_list:`
    - ng_ins_pair = [(stan_ins, toyo_ins), (stan_ins, toyo_ins), ...]
    - toyo_matched_ins = [toyo_ins, toyo_ins,....]
1. stan_instance_listのorder_noが一致しなかったものを、stan_unmatched_insに追加する。
    - stan_unmatched_ins = [stan_ins, stan_ins, stan_ins,...]
1. stan_unmatched_insのhinban,mukesaki, noukiが一致するものを、toyo_instance_listから探して、単価と数量を比較し、一致していなかったら、ng_ins_pairに追加する。一致したら、toyo_matched_insに追加する。
    - `for stan_ins in stan_unmatched_ins:`
    - `   for toyo_ins in toyo_instance_list:`
1. stan_unmatched_insのhinban,mukesaki, noukiが最後まで一致しなかったら、stan_unmathed_ins2に追加する。
1. toyo_matched_insとtoyo_instance_listを比較して、toyo_instance_listの中で、toyo_matched_insに含まれていないものを、toyo_unmatched_insに追加する。
1. ng_ins_pair, stan_unmatched_ins2, toyo_unmatched_insをExcelに出力する。

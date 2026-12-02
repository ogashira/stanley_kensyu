from typing import Dict, List, Tuple
from i_kensyu import IKensyu
from excel import Excel
from i_uri_data import IUriData

class CheckUriData:
    def __init__(self, toyo_kensyu: IKensyu, 
                 stan_kensyu: IKensyu, excel: Excel) -> None:

        self._toyo_kensyu = toyo_kensyu
        self._stan_kensyu = stan_kensyu
        self._excel = excel

    def check_uri_amounts(self) -> None:
        '''
        uri_amounts_dicのtoyoとstanの値を比較して、差異があればExcelに書き込む
        {'hadano':{'last26Deli_to_this25Deli': 0, 'this1Deli_to_this25Deli': 0,}
        スタンレーの熊本の売上は、浜松に合算されている。東洋は熊本の売上は
        浜松に合算されていないので、熊本の売上は0になる。
        '''
        toyo_uri_amounts_dic = self._toyo_kensyu.get_uri_amounts_dic()
        stan_uri_amounts_dic = self._stan_kensyu.get_uri_amounts_dic()


        hadano_last26Deli_to_this25Deli     = False
        hamamatsu_last26Deli_to_this25Deli     = False
        okazaki_last26Deli_to_this25Deli     = False
        hiroshima_last26Deli_to_this25Deli     = False
        kumamoto_last26Deli_to_this25Deli     = False
        hadano_this1Deli_to_this25Deli   = False
        hamamatsu_this1Deli_to_this25Deli   = False
        okazaki_this1Deli_to_this25Deli   = False
        hiroshima_this1Deli_to_this25Deli   = False
        kumamoto_this1Deli_to_this25Deli   = False
        hadano_this26Deli_to_thisEndDeli   = False
        hamamatsu_this26Deli_to_thisEndDeli   = False
        okazaki_this26Deli_to_thisEndDeli   = False
        hiroshima_this26Deli_to_thisEndDeli   = False
        kumamoto_this26Deli_to_thisEndDeli   = False
        hadano_last26Deli_to_lastEndDeli = False
        hamamatsu_last26Deli_to_lastEndDeli = False
        okazaki_last26Deli_to_lastEndDeli = False
        hiroshima_last26Deli_to_lastEndDeli = False
        kumamoto_last26Deli_to_lastEndDeli = False

        hadano_last26Deli_to_this25Deli     = \
                (toyo_uri_amounts_dic['hadano']['last26Deli_to_this25Deli'] == 
                 stan_uri_amounts_dic['hadano']['last26Deli_to_this25Deli'])
        hamamatsu_last26Deli_to_this25Deli     = \
                (toyo_uri_amounts_dic['hamamatsu']['last26Deli_to_this25Deli'] +
                 toyo_uri_amounts_dic['kumamoto']['last26Deli_to_this25Deli'] ==
                 stan_uri_amounts_dic['hamamatsu']['last26Deli_to_this25Deli'])
        okazaki_last26Deli_to_this25Deli     = \
                (toyo_uri_amounts_dic['okazaki']['last26Deli_to_this25Deli'] ==
                 stan_uri_amounts_dic['okazaki']['last26Deli_to_this25Deli'])
        hiroshima_last26Deli_to_this25Deli     = \
                (toyo_uri_amounts_dic['hiroshima']['last26Deli_to_this25Deli'] ==
                 stan_uri_amounts_dic['hiroshima']['last26Deli_to_this25Deli']) 
        kumamoto_last26Deli_to_this25Deli     = \
                (0 ==
                 stan_uri_amounts_dic['kumamoto']['last26Deli_to_this25Deli'])
        hadano_this1Deli_to_this25Deli   = \
                (toyo_uri_amounts_dic['hadano']['this1Deli_to_this25Deli'] ==
                 stan_uri_amounts_dic['hadano']['this1Deli_to_this25Deli'])
        hamamatsu_this1Deli_to_this25Deli   = \
                (toyo_uri_amounts_dic['hamamatsu']['this1Deli_to_this25Deli'] +
                 toyo_uri_amounts_dic['kumamoto']['this1Deli_to_this25Deli'] ==
                 stan_uri_amounts_dic['hamamatsu']['this1Deli_to_this25Deli'])
        okazaki_this1Deli_to_this25Deli   = \
                (toyo_uri_amounts_dic['okazaki']['this1Deli_to_this25Deli'] ==
                 stan_uri_amounts_dic['okazaki']['this1Deli_to_this25Deli'])
        hiroshima_this1Deli_to_this25Deli   = \
                (toyo_uri_amounts_dic['hiroshima']['this1Deli_to_this25Deli'] ==
                 stan_uri_amounts_dic['hiroshima']['this1Deli_to_this25Deli'])
        kumamoto_this1Deli_to_this25Deli   = \
                (0 ==
                 stan_uri_amounts_dic['kumamoto']['this1Deli_to_this25Deli'])
        hadano_this26Deli_to_thisEndDeli   = \
                (toyo_uri_amounts_dic['hadano']['this26Deli_to_thisEndDeli'] ==
                 stan_uri_amounts_dic['hadano']['this26Deli_to_thisEndDeli'])
        hamamatsu_this26Deli_to_thisEndDeli   = \
                (toyo_uri_amounts_dic['hamamatsu']['this26Deli_to_thisEndDeli'] +
                 toyo_uri_amounts_dic['kumamoto']['this26Deli_to_thisEndDeli'] ==
                 stan_uri_amounts_dic['hamamatsu']['this26Deli_to_thisEndDeli'])
        okazaki_this26Deli_to_thisEndDeli   = \
                (toyo_uri_amounts_dic['okazaki']['this26Deli_to_thisEndDeli'] ==
                 stan_uri_amounts_dic['okazaki']['this26Deli_to_thisEndDeli'])
        hiroshima_this26Deli_to_thisEndDeli   = \
                (toyo_uri_amounts_dic['hiroshima']['this26Deli_to_thisEndDeli'] ==
                 stan_uri_amounts_dic['hiroshima']['this26Deli_to_thisEndDeli'])
        kumamoto_this26Deli_to_thisEndDeli   = \
                (0 ==
                 stan_uri_amounts_dic['kumamoto']['this26Deli_to_thisEndDeli'])
        hadano_last26Deli_to_lastEndDeli = \
                (toyo_uri_amounts_dic['hadano']['last26Deli_to_lastEndDeli'] ==
                 stan_uri_amounts_dic['hadano']['last26Deli_to_lastEndDeli'])
        hamamatsu_last26Deli_to_lastEndDeli = \
                (toyo_uri_amounts_dic['hamamatsu']['last26Deli_to_lastEndDeli'] +
                 toyo_uri_amounts_dic['kumamoto']['last26Deli_to_lastEndDeli'] ==
                 stan_uri_amounts_dic['hamamatsu']['last26Deli_to_lastEndDeli'])
        okazaki_last26Deli_to_lastEndDeli = \
                (toyo_uri_amounts_dic['okazaki']['last26Deli_to_lastEndDeli'] ==
                 stan_uri_amounts_dic['okazaki']['last26Deli_to_lastEndDeli'])
        hiroshima_last26Deli_to_lastEndDeli = \
                (toyo_uri_amounts_dic['hiroshima']['last26Deli_to_lastEndDeli'] ==
                 stan_uri_amounts_dic['hiroshima']['last26Deli_to_lastEndDeli'])
        kumamoto_last26Deli_to_lastEndDeli = \
                (0 ==
                 stan_uri_amounts_dic['kumamoto']['last26Deli_to_lastEndDeli'])

        amount_checks = {
            'hadano_last26Deli_to_this25Deli': hadano_last26Deli_to_this25Deli,
            'hamamatsu_last26Deli_to_this25Deli': 
                                            hamamatsu_last26Deli_to_this25Deli,
            'okazaki_last26Deli_to_this25Deli': 
                                            okazaki_last26Deli_to_this25Deli,
            'hiroshima_last26Deli_to_this25Deli': 
                                            hiroshima_last26Deli_to_this25Deli,
            'kumamoto_last26Deli_to_this25Deli': 
                                            kumamoto_last26Deli_to_this25Deli,
            'hadano_this1Deli_to_this25Deli': hadano_this1Deli_to_this25Deli,
            'hamamatsu_this1Deli_to_this25Deli': 
                                            hamamatsu_this1Deli_to_this25Deli,
            'okazaki_this1Deli_to_this25Deli': okazaki_this1Deli_to_this25Deli,
            'hiroshima_this1Deli_to_this25Deli': 
                                            hiroshima_this1Deli_to_this25Deli,
            'kumamoto_this1Deli_to_this25Deli': 
                                            kumamoto_this1Deli_to_this25Deli,
            'hadano_this26Deli_to_thisEndDeli': 
                                            hadano_this26Deli_to_thisEndDeli,
            'hamamatsu_this26Deli_to_thisEndDeli': 
                                            hamamatsu_this26Deli_to_thisEndDeli,
            'okazaki_this26Deli_to_thisEndDeli': 
                                            okazaki_this26Deli_to_thisEndDeli,
            'hiroshima_this26Deli_to_thisEndDeli': 
                                            hiroshima_this26Deli_to_thisEndDeli,
            'kumamoto_this26Deli_to_thisEndDeli': 
                                            kumamoto_this26Deli_to_thisEndDeli,
            'hadano_last26Deli_to_lastEndDeli': 
                                            hadano_last26Deli_to_lastEndDeli,
            'hamamatsu_last26Deli_to_lastEndDeli': 
                                            hamamatsu_last26Deli_to_lastEndDeli,
            'okazaki_last26Deli_to_lastEndDeli': 
                                            okazaki_last26Deli_to_lastEndDeli,
            'hiroshima_last26Deli_to_lastEndDeli': 
                                            hiroshima_last26Deli_to_lastEndDeli,
            'kumamoto_last26Deli_to_lastEndDeli': 
                                            kumamoto_last26Deli_to_lastEndDeli
        }

        self._excel.write_amount_check_to_ws(amount_checks)


    def check_uris_data(self) -> None:
        toyo_uri_instances = self._toyo_kensyu.get_uri_instances()
        stan_uri_instances = self._stan_kensyu.get_uri_instances()
        # 'hadano': [IUriData, IUriData, ...], 'hamamatsu': [IUriData, IUriData, ...], ...}
        toyo_instance_list = [ins for instances in toyo_uri_instances.values() 
                                                           for ins in instances]
        stan_instance_list = [ins for instances in stan_uri_instances.values() 
                                                           for ins in instances]
        # [IUriData, IUriData, ...]

        stan_unmatched_ins: List[IUriData] = []
        stan_unmatched_ins2: List[IUriData] = []
        toyo_matched_ins: List[IUriData] = []
        ng_ins_pairs: List[Tuple[IUriData,IUriData]] = []
        toyo_unmatched_ins: List[IUriData] = []
        for stan_ins in stan_instance_list:
            matched_flg: bool = False
            s_order_no = stan_ins.get_uri_infos()['order_no']
            s_tanka = stan_ins.get_uri_infos()['tanka']
            s_qty = stan_ins.get_uri_infos()['qty']
            for toyo_ins in toyo_instance_list:
                t_order_no = toyo_ins.get_uri_infos()['order_no']
                t_tanka = toyo_ins.get_uri_infos()['tanka']
                t_qty = toyo_ins.get_uri_infos()['qty']

                if not s_order_no:
                    break
                if not t_order_no:
                    break

                if  s_order_no == t_order_no: 
                    toyo_matched_ins.append(toyo_ins)
                    if s_tanka == t_tanka and s_qty == t_qty:
                        matched_flg = True
                        break
                    else:
                        ng_ins_pairs.append((stan_ins, toyo_ins))
                        matched_flg = True
                        break

            if not matched_flg:
                stan_unmatched_ins.append(stan_ins)
            # stan_unmatched_insに残ったインスタンスは、東洋のインスタンスと一致しないもの
            
        for stan_ins in stan_unmatched_ins:
            matched_flg: bool = False
            s_mukesaki = stan_ins.get_uri_infos()['mukesaki']
            s_order_no = stan_ins.get_uri_infos()['order_no']
            s_hinban = stan_ins.get_uri_infos()['hinban']
            s_deli_day = stan_ins.get_uri_infos()['deli_day']
            s_tanka = stan_ins.get_uri_infos()['tanka']
            s_qty = stan_ins.get_uri_infos()['qty']
            for toyo_ins in toyo_instance_list:
                t_mukesaki = toyo_ins.get_uri_infos()['mukesaki']
                if t_mukesaki == 'kumamoto':
                    t_mukesaki = 'hamamatsu'
                t_order_no = toyo_ins.get_uri_infos()['order_no']
                t_hinban = toyo_ins.get_uri_infos()['hinban']
                t_deli_day = toyo_ins.get_uri_infos()['deli_day']
                t_tanka = toyo_ins.get_uri_infos()['tanka']
                t_qty = toyo_ins.get_uri_infos()['qty']

                if not s_hinban: 
                    break
                if not t_hinban:
                    break

                if (s_mukesaki == t_mukesaki and 
                    s_hinban == t_hinban and 
                    s_deli_day == t_deli_day):
                    toyo_matched_ins.append(toyo_ins)
                    if s_tanka == t_tanka and s_qty == t_qty: 
                        matched_flg = True
                        break
                    else:
                        ng_ins_pairs.append((stan_ins, toyo_ins))
                        matched_flg = True
                        break
            if not matched_flg:
                stan_unmatched_ins2.append(stan_ins)

        # toyo_matched_insとtoyo_instance_listの差分をtoyo_unmatched_insに入れる
        # 同時に品番が空のインスタンスは除外する
        for toyo_ins in toyo_instance_list:
            if not toyo_ins.get_uri_infos()['hinban']:
                continue
            if toyo_ins not in toyo_matched_ins:
                toyo_unmatched_ins.append(toyo_ins)

        # 品番が空のスタンレーのインスタンスは除外する
        stan_unmatched_ins3 = []
        for ins in stan_unmatched_ins2:
            if not ins.get_uri_infos()['hinban']:
                continue
            stan_unmatched_ins3.append(ins)

        # ng_ins_pairs, stan_unmatched_ins2, toyo_unmatched_insをExcelに書き込む
        self._excel.write_ng_ins_pairs_to_ws(ng_ins_pairs)
        self._excel.write_stan_unmatched_ins_to_ws(stan_unmatched_ins3)
        self._excel.write_toyo_unmatched_ins_to_ws(toyo_unmatched_ins)



    def excel_save(self)-> None:
        self._excel.save_file()

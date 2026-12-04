import sys
import yaml
from typing import List, Dict, TYPE_CHECKING, Optional, Any
from date_manage import DateManage
from data_processing import DataProcessing
from instance_factory import InstanceFactory
from i_kensyu import IKensyu
from get_paths import get_yaml_path
from check_uri_data import CheckUriData
from get_idx import GetIdx


# 実行時にはインポートせず、型チェックの為だけに書く
if TYPE_CHECKING:
    from i_uri_data import IUriData
    from excel import Excel
class Flow:

    @classmethod
    def start(cls) ->None:

        date_manage = DateManage()
        this_month = date_manage.year_month_input() 

        this_month_end: str= date_manage.get_this_month_end(this_month)
        last_month: str = date_manage.get_last_month(this_month)
        last_month_end: str = date_manage.get_last_month_end(this_month)
        last_month_26 = last_month + '26'

        dates_dic: Dict[str, str] = {
                'this_month': this_month, 
                'last_month': last_month, 
                'this_month_end': this_month_end, 
                'last_month_end': last_month_end
        }

        '''
        toyoデータ>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
        toyo_dataの要素' '(空白）は''（空文字）に変換済みfetch_data()内
        '''
        fetch_uri_data = InstanceFactory.get_fetchUriData(
                last_month_26, this_month_end
        )
        try:
            toyo_data_col, toyo_data = fetch_uri_data.fetch_data()
        except Exception as e:
            print(f"SQLサーバーからデータ取得失敗です。中止します:{e}")
            InstanceFactory.delete_cnxn()
            sys.exit(1)

        # mukesakis_data = {"hadano":[[data_一行], [data__一行]....], 
        #                  "hamamatsu": [[data_一行], [data__一行]..]}
        data_processing = DataProcessing()
        mukesakis_data_toyo = data_processing.create_mukesakis_data(
                                               toyo_data_col, toyo_data)
    
        # ToyoKensyuのインスタンス生成
        toyo_kensyu: IKensyu = InstanceFactory.get_ToyoKensyu(
                mukesakis_data_toyo, toyo_data_col, dates_dic
        )
        # toyo_kensyuのデータをExcelに書き込む
        toyo_kensyu.write_amount_to_ws()
        toyo_kensyu.excel_save()

        '''
        stanleyデータ>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
        '''
        # StanleyKensyu_dataを取得する。
        fetch_stan_kensyu_data = InstanceFactory.get_FetchStanKensyuData()
        try:
            stan_data_col, stan_data_last_month = \
                              fetch_stan_kensyu_data.fetch_data(last_month) 
            _, stan_data_this_month = fetch_stan_kensyu_data.fetch_data(this_month)
        except FileNotFoundError as e:
            print(f"スタンレー検収データがみつかりません。中止します:{e}")
            InstanceFactory.delete_cnxn()
            sys.exit(1)

        # stan_data_last_monthとstan_data_this_monthのdeli_dayが本当に先月と
        # 今月になっているかをチェックする。
        delimonth_is_lastmonth:bool = False
        delimonth_is_thismonth:bool = False
        delimonth_is_lastmonth = cls._check_deli_month(stan_data_last_month, 
                                                  stan_data_col, last_month)
        delimonth_is_thismonth = cls._check_deli_month(stan_data_this_month, 
                                                  stan_data_col, this_month)
        if not delimonth_is_lastmonth:
            print(f"スタンレー検収データ{last_month}.tsvが先月ではありません。中止します")
            InstanceFactory.delete_cnxn()
            sys.exit(1)
        if not delimonth_is_thismonth:
            print(f"スタンレー検収データ{this_month}.tsvが今月ではありません。中止します")
            InstanceFactory.delete_cnxn()
            sys.exit(1)

        # 先月と今月のデータを結合する
        stan_data = stan_data_last_month + stan_data_this_month

        # stanley_kensyu.yamlを取得
        yaml_path: str = get_yaml_path()
        with open(yaml_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        ics_nos: Dict[str, str] = data["ICSNo"]
        factory_codes: Dict[str, str] = data["stanley_factory_code"]
        if not(ics_nos and factory_codes):
            print("stanley_kensyu.yamlのICSNoまたはstanley_factory_codeがありません。中止します")
            sys.exit(1)

        # stan_data_colとstan_dataを編集する
        try:
            edited_col, edited_stan_data = data_processing.edit_stan_data(
                stan_data_col, stan_data, ics_nos, factory_codes, dates_dic)
        except ValueError as e:
            print(f"スタンレー検収データの編集中にエラーです。中止します:{e}")
            InstanceFactory.delete_cnxn()
            sys.exit(1)

        # mukesakis_data_stan = {"hadano":[[data_一行], [data__一行]....], 
        #                  "hamamatsu": [[data_一行], [data__一行]..]}
        mukesakis_data_stan = data_processing.create_mukesakis_data(
                                               edited_col, edited_stan_data)
        # StanKensyuのインスタンス生成
        stan_kensyu: IKensyu = InstanceFactory.get_StanKensyu(
                mukesakis_data_stan, edited_col, dates_dic
        )
        # stan_kensyuのデータをExcelに書き込む
        stan_kensyu.write_amount_to_ws()
        stan_kensyu.excel_save()

        '''
        CheckUriDataのインスタンスを生成する>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
        '''
        try:
            check_uri_data: CheckUriData = InstanceFactory.get_CheckUriData()
        except ValueError as e:
            print(f"CheckUriDataのインスタンス生成に失敗しました。中止します:{e}")
            InstanceFactory.delete_cnxn()
            sys.exit(1)

        check_uri_data.check_uri_amounts()
        check_uri_data.check_uris_data()
        
        check_uri_data.excel_save()

        InstanceFactory.delete_cnxn()
        print('プログラム終了です。')
        print(f'検収結果を{this_month}.xlsxに書き込みました。')


    @classmethod
    def _check_deli_month(cls, data: List[List[Any]], col: List[str],
                            month: str) -> bool:
            '''
            dataのdeli_dayがmonthであるかをチェックする。
            month = '202607'のような文字列。これを2607のようにして、
            deli_dayの先頭4文字と比較する。
            '''
            month = month[2:6]  # '202607' -> '2607'
            deli_day_idx = GetIdx.get_idx(col, "deli_day")
            for line in data:
                if not line[deli_day_idx].startswith(month):
                    return False
            return True

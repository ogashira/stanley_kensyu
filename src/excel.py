import platform
import os
import openpyxl
import pandas as pd
import subprocess
from typing import List, Dict, Tuple
from openpyxl.styles.borders import Border, Side
from openpyxl.styles.fonts import Font
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.worksheet.cell_range import CellRange

from get_paths import get_excel_output_path, get_format_excel_fullpath
from i_uri_data import IUriData


class Excel:

    def __init__(self, this_month: str)->None:

        self._this_month: str = this_month

        self.cols_dic: dict = {
            'STAN_COL_last26Deli_to_this25Deli': 2, 
            'STAN_COL_this1Deli_to_this25Deli': 3, 
            'STAN_COL_this26Deli_to_thisEndDeli': 4, 
            'STAN_COL_last26Deli_to_lastEndDeli': 5, 
            'TOYO_COL_last26Deli_to_this25Deli': 8, 
            'TOYO_COL_this1Deli_to_this25Deli': 9, 
            'TOYO_COL_this26Deli_to_thisEndDeli': 10,
            'TOYO_COL_last26Deli_to_lastEndDeli': 11,
            'TOYO_COL_lastShip_to_thisDeli': 12,
            'TOYO_COL_this1Ship_to_this25Deli': 13,
            'AMOUNT_CHECK_COL_last26Deli_to_this25Deli': 2,
            'AMOUNT_CHECK_COL_this1Deli_to_this25Deli': 3, 
            'AMOUNT_CHECK_COL_this26Deli_to_thisEndDeli': 4, 
            'AMOUNT_CHECK_COL_last26Deli_to_lastEndDeli': 5
        }

        self.rows_dic: dict = {
            'ROW_HADANO': 3,
            'ROW_HAMAMATSU': 4,
            'ROW_OKAZAKI': 5,
            'ROW_HIROSHIMA': 6,
            'ROW_KUMAMOTO': 7,
            'ROW_TOTAL': 8,
            'ROW_TAX': 9,
            'ROW_AMOUNT_INCLUDING_TAX': 10,
            'AMOUNT_CHECK_ROW_HADANO': 13,
            'AMOUNT_CHECK_ROW_HAMAMATSU': 14,
            'AMOUNT_CHECK_ROW_OKAZAKI': 15,
            'AMOUNT_CHECK_ROW_HIROSHIMA': 16,
            'AMOUNT_CHECK_ROW_KUMAMOTO': 17
        }

        format_fullpath: str = get_format_excel_fullpath()
        self.wb:openpyxl.Workbook = openpyxl.load_workbook(
                filename= format_fullpath, data_only=True)
        self.ws:Worksheet = self.wb['kensyu']

        self.ws['C1'].value = f'検収月: {this_month}'
        self.ws['C1'].font = Font(bold=True)


    def write_uri_mount_to_ws_toyo(self, mukesaki: str, period: str,
                              uri_amount: int) -> None:
        row: int = self.rows_dic[f'ROW_{mukesaki.upper()}']
        col: int = self.cols_dic[f'TOYO_COL_{period}']
        self.ws.cell(row=row, column=col, value=uri_amount)


    def write_uri_total_to_ws_toyo(self, period: str,
                              uri_total: int) -> None:
        row: int = self.rows_dic['ROW_TOTAL']
        col: int = self.cols_dic[f'TOYO_COL_{period}']
        self.ws.cell(row=row, column=col, value=uri_total)
        

    def write_uri_mount_to_ws_stan(self, mukesaki: str, period: str,
                              uri_amount: int) -> None:
        row: int = self.rows_dic[f'ROW_{mukesaki.upper()}']
        col: int = self.cols_dic[f'STAN_COL_{period}']
        self.ws.cell(row=row, column=col, value=uri_amount)


    def write_uri_total_to_ws_stan(self, period: str,
                              uri_total: int) -> None:
        row: int = self.rows_dic['ROW_TOTAL']
        col: int = self.cols_dic[f'STAN_COL_{period}']
        self.ws.cell(row=row, column=col, value=uri_total)
        

    def write_tax_total_to_ws_stan(self, period: str,
                              tax_total: int) -> None:
        row: int = self.rows_dic['ROW_TAX']
        col: int = self.cols_dic[f'STAN_COL_{period}']
        self.ws.cell(row=row, column=col, value=tax_total)
        

    def write_amount_check_to_ws(self, amount_checks: Dict[str, bool]) -> None:
        for strs, hantei_bool in amount_checks.items():
            mukesaki = strs.split('_', 1)[0] # hadano
            period = strs.split('_', 1)[1] # last26Deli_to_this25Deli
            row: int = self.rows_dic[f'AMOUNT_CHECK_ROW_{mukesaki.upper()}']
            col: int = self.cols_dic[f'AMOUNT_CHECK_COL_{period}']
            hantei: str = 'NG'
            if hantei_bool:
                hantei: str = 'OK'
            cell = self.ws.cell(row=row, column=col, value=hantei)  
            if hantei == 'NG':
                cell.font = Font(bold=True, color='FF0000')


    def write_ng_ins_pairs_to_ws(self, 
                          ng_ins_pairs: List[Tuple[IUriData,IUriData]]) -> None:
        if not ng_ins_pairs:
            return

        input_row: int =  self.ws.max_row + 1
        cell = self.ws.cell(row=input_row, column= 1, 
                            value='一致しないデータのペア')
        cell.font = Font(bold=True)
        input_row += 1

        for stan_ins, toyo_ins in ng_ins_pairs:
            s_mukesaki = stan_ins.get_uri_infos()['mukesaki']
            s_order_no = stan_ins.get_uri_infos()['order_no']
            s_hinban = stan_ins.get_uri_infos()['hinban']
            s_deli_day = stan_ins.get_uri_infos()['deli_day']
            s_qty = stan_ins.get_uri_infos()['qty']
            s_tanka = stan_ins.get_uri_infos()['tanka']
            t_mukesaki = toyo_ins.get_uri_infos()['mukesaki']
            t_order_no = toyo_ins.get_uri_infos()['order_no']
            t_hinban = toyo_ins.get_uri_infos()['hinban']
            t_deli_day = toyo_ins.get_uri_infos()['deli_day']
            t_qty = toyo_ins.get_uri_infos()['qty']
            t_tanka = toyo_ins.get_uri_infos()['tanka']

            self.ws.cell(row=input_row, column=1, value='Stanley')
            self.ws.cell(row=input_row, column=2, value=s_order_no)
            self.ws.cell(row=input_row, column=3, value=s_hinban)
            self.ws.cell(row=input_row, column=5, value=s_mukesaki)
            self.ws.cell(row=input_row, column=6, value=s_deli_day)
            self.ws.cell(row=input_row, column=7, value=s_qty)
            self.ws.cell(row=input_row, column=8, value=s_tanka)
            input_row += 1
            self.ws.cell(row=input_row, column=1, value='Toyo')
            self.ws.cell(row=input_row, column=2, value=t_order_no)
            self.ws.cell(row=input_row, column=3, value=t_hinban)
            self.ws.cell(row=input_row, column=5, value=t_mukesaki)
            self.ws.cell(row=input_row, column=6, value=t_deli_day)
            self.ws.cell(row=input_row, column=7, value=t_qty)
            self.ws.cell(row=input_row, column=8, value=t_tanka)
            input_row += 1

    def write_stan_unmatched_ins_to_ws(self, 
                          stan_unmatched_ins2:List[IUriData]) -> None:

        if not stan_unmatched_ins2:
            return

        input_row: int =  self.ws.max_row + 1
        cell = self.ws.cell(row=input_row, column= 1, 
                            value='スタンレーにあって東洋にないデータ')
        cell.font = Font(bold=True)
        input_row += 1

        for ins in stan_unmatched_ins2:
            mukesaki = ins.get_uri_infos()['mukesaki']
            order_no = ins.get_uri_infos()['order_no']
            hinban = ins.get_uri_infos()['hinban']
            deli_day = ins.get_uri_infos()['deli_day']
            qty = ins.get_uri_infos()['qty']
            tanka = ins.get_uri_infos()['tanka']

            self.ws.cell(row=input_row, column=1, value='Stanley')
            self.ws.cell(row=input_row, column=2, value=order_no)
            self.ws.cell(row=input_row, column=3, value=hinban)
            self.ws.cell(row=input_row, column=5, value=mukesaki)
            self.ws.cell(row=input_row, column=6, value=deli_day)
            self.ws.cell(row=input_row, column=7, value=qty)
            self.ws.cell(row=input_row, column=8, value=tanka)

            input_row +=1

    def write_toyo_unmatched_ins_to_ws(self, 
                           toyo_unmatched_ins:List[IUriData]) -> None:

        if not toyo_unmatched_ins:
            return
        input_row: int =  self.ws.max_row + 1
        cell = self.ws.cell(row=input_row, column= 1, 
                            value='東洋にあってスタンレーにないデータ')
        cell.font = Font(bold=True)
        input_row += 1

        for ins in toyo_unmatched_ins:
            mukesaki = ins.get_uri_infos()['mukesaki']
            order_no = ins.get_uri_infos()['order_no']
            hinban = ins.get_uri_infos()['hinban']
            deli_day = ins.get_uri_infos()['deli_day']
            qty = ins.get_uri_infos()['qty']
            tanka = ins.get_uri_infos()['tanka']

            self.ws.cell(row=input_row, column=1, value='Toyo')
            self.ws.cell(row=input_row, column=2, value=order_no)
            self.ws.cell(row=input_row, column=3, value=hinban)
            self.ws.cell(row=input_row, column=5, value=mukesaki)
            self.ws.cell(row=input_row, column=6, value=deli_day)
            self.ws.cell(row=input_row, column=7, value=qty)
            self.ws.cell(row=input_row, column=8, value=tanka)

            input_row +=1


    def save_file(self)->None:
        output_path: str = get_excel_output_path()
        try:
            self.wb.save(filename= f'{output_path}{self._this_month}.xlsx')
        except Exception:
            print('ファイルを保存できません。record_sheet.xlsxを閉じてください')
    

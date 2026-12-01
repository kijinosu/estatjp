"""This estatjp.xlsx.cof submodule performs common tasks for working with xlsx files that are in column-oriented format.

"""
import re
import datetime as dt
from openpyxl import load_workbook
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.worksheet.cell_range import (CellRange)
from pandas import DataFrame

def create_dataframe(
        wsheet,
        coordinates ):
    """Grabbing the stub and crown dictionaries, scan the numerical data rows to create a list of row dictionaries. Create pandas.DataFrame from that list

    :param wsheet: Active worksheet containing subject table
    :type wsheet: Worksheet

    :param coordinates: Coordinate range of table in Excel column/row format
    :type coordinates: str

    :return: data frame
    :rtype: pandas.DataFrame

    """
    range = CellRange(range_string=coordinates)
    # get column names from top row
    colnames = [wsheet.cell(row=cell[0], column=cell[1]).value for cell in range.top]
    range.shrink(top=1)
    colvalues = [
        [cell for cell in col]
        for col in wsheet.iter_cols(
            min_col=range.min_col, 
            min_row=range.min_row,
            max_col=range.max_col,
            max_row=range.max_row,
            values_only=True )
    ]

    dfdata = dict(zip(colnames, colvalues))
    df = DataFrame(data=dfdata, dtype=str)
    return df

def get_table_metainfo(wsheet, verbose=False):
    """Column-oriented tables may have metadata above them and footnotes below.
    get_table_metainfo extracts leading metadata, checks for footnotes, and returns 
    the coordinates of the core table, which is headed by column names.

    :param wsheet: Worksheet with column-oriented table.
    :type wsheet: openpyxl.worksheet.worksheet

    :param verbose: Provide messaging to track progress.
    :type verbose: bool

    :return: Dictionary containing metadata, coordinates of table, and footnotes if present.
    :rtype: dictionary
    
    """
    metadata = {}
    coord = wsheet.dimensions
    stated_range = CellRange(coord)
    if verbose == True:
        print('Top row: ' + str(stated_range.top))
        print('Bottom row: ' + str(stated_range.bottom))

    # shrink stated_range down one row at a time until reach full row
    while stated_range.top[0][0] < stated_range.bottom[0][0]:
        has_no_empty_cell = True
        valstr = ''
        for cell in stated_range.top:
            val = wsheet.cell(row=cell[0], column=cell[1]).value
            if val == None:
                has_no_empty_cell = False
            else:
                valstr = valstr + str(val)
    
        if has_no_empty_cell == True:
            break
        else:
            if len(valstr) > 0:
                valsplit = re.split(r'：', valstr)
                if len(valsplit) == 2:
                    metadata[valsplit[0]] = valsplit[1]
            stated_range.shrink(top=1)

    # shrink state_range up one row at a time until reach full row
    while stated_range.top[0][0] < stated_range.bottom[0][0]:
        has_no_empty_cell = True
        valstr = ''
        for cell in stated_range.bottom:
            val = wsheet.cell(row=cell[0], column=cell[1]).value
            if val == None:
                has_no_empty_cell = False
            else:
                valstr = valstr + str(val)
    
        if has_no_empty_cell == True:
            break
        else:
            if len(valstr) > 0:
                metadata['note'] = re.sub(r'[\s\n\u3000]' , '', valstr)
            stated_range.shrink(bottom=1)

    metadata['table_range'] = stated_range.coord

    return metadata



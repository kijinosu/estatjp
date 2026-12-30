"""A module for working with e-Stat data retrieved in XML format.

The API provides data in CSV, JSON and XML formats. It implements features of the [e-Stat API Version 4.4](https://www.e-stat.go.jp/api/api-info/e-stat-manual/#api_4_4).

    :param filterset: A set of key/value pairs with the values being lists
    :type filterset: dictionary

"""
from estatjp import exceptions as xs
try:
    from pathlib import Path
except ImportError as ie:
    raise xs.ModuleImportError(f"Cannot load module pathlib.Path (estatjp.xml): {ie}") from ie
except ModuleNotFoundError as mnf:
    raise xs.ModuleNotFoundError(f"Module pathlib.Path not found (estatjp.xml): {mnf}") from mnf
except Exception as e:
    raise xs.UnhandledPythonError(f"Unhandled error when loading pathlib.Path (estatjp.xml): {e}") from e

try:
    from lxml import etree
except ImportError as ie:
    raise xs.ModuleImportError(f"Cannot load module lxml.etree (estatjp.xml): {ie}") from ie
except ModuleNotFoundError as mnf:
    raise xs.ModuleNotFoundError(f"Module lxml.etree not found (estatjp.xml): {mnf}") from mnf
except Exception as e:
    raise xs.UnhandledPythonError(f"Unhandled error when loading lxml.etree (estatjp.xml): {e}") from e

try:
    from pandas import DataFrame
except ImportError as ie:
    raise xs.ModuleImportError(f"Cannot load module pandas.DataFrame (estatjp.xml): {ie}") from ie
except ModuleNotFoundError as mnf:
    raise xs.ModuleNotFoundError(f"Module pandas.DataFrame not found (estatjp.xml): {mnf}") from mnf
except Exception as e:
    raise xs.UnhandledPythonError(f"Unhandled error when loading pandas.DataFrame (estatjp.xml): {e}") from e

try:
    from estatjp import api
except ImportError as ie:
    raise xs.ModuleImportError(f"Cannot load module estatjp.api (estatjp.xml): {ie}") from ie
except ModuleNotFoundError as mnf:
    raise xs.ModuleNotFoundError(f"Module estatjp.api not found (estatjp.xml): {mnf}") from mnf
except Exception as e:
    raise xs.UnhandledPythonError(f"Unhandled error when loading estatjp.api (estatjp.xml): {e}") from e


def get_data_catalog(filterset, savefile):
    """Get a data catalog determined by the filter set and save it.

    :param filterset: A set of key/value pairs with the values being lists
    :type filterset: dictionary

    :param savefile: Path to file in which to save response content
    :type savefile: pathlib.Path

    :return: Path to the saved catalog file.
    :rtype: pathlib.Path


    """
    searchurl = "https://api.e-stat.go.jp/rest/3.0/app/getDataCatalog?appId="

    try:
        searchurl = api.insert_appid(searchurl)
    except xs.DotenvError as de:
        de.add_note(f"From get_data_catalog")
        raise xs.DotenvError(de)
    except Exception as e:
        e.add_note(f"Undetermined error from get_data_catalog")
        raise Exception(e)

    searchurl = api.insert_filter_set(searchurl, filterset)

    saveddata = api.get_stats_info_chunked(searchurl, savefile)

    return saveddata

def create_resource_inventory(filterset, rawfile, processedfile):
    """Given a search filter set, download the data catalog and extract table
    of resources.

    :param filterset: A set of key/value pairs with the values being lists
    :type filterset: dictionary

    :param rawfile: Path to file in which to save xml content of response
    :type rawfile: pathlib.Path

    :param processedfile: Path to file in which to save resulting DataFrame
    :type processedfile: pathlib.Path

    :return: Resulting DataFrame
    :rtype: pandas.DataFrame

    """
    savedcatalog = get_data_catalog(filterset, rawfile)
    bytesfile = open(savedcatalog, "rb")
    tree = etree.parse(bytesfile)
    retrievaldate = tree.xpath('/GET_DATA_CATALOG/RESULT/DATE/text()')[0]
    dcatinfos = tree.xpath('/GET_DATA_CATALOG/DATA_CATALOG_LIST_INF/DATA_CATALOG_INF')

    varDataset = {
        'stat_code': 'STAT_NAME/@code',
        'stat_name': 'STAT_NAME/text()',
        'stat_survey_date': 'TITLE/SURVEY_DATE/text()',
        'stat_release_date': 'RELEASE_DATE/text()',
        'stat_modify_date': 'LAST_MODIFIED_DATE/text()'
    }

    varResource = {
        'resource_id': '@id',
        'table_no': 'TITLE/TABLE_NO/text()',
        'table_name': 'TITLE/TABLE_NAME/text()',
        'url': 'URL/text()',
        'format': 'FORMAT/text()',
        'res_release_date': 'RELEASE_DATE/text()',
        'res_modify_date': 'LAST_MODIFIED_DATE/text()',
        'language': 'LANGUAGE/text()'
    }

    dictcat = {
        'retrieval_date': [],
        'cat_info_id': []
    }
    for k in varDataset.keys():
        dictcat[k] = []
    for k in varResource.keys():
        dictcat[k] = []

    for dcatinf in dcatinfos:
        resources =  dcatinf.xpath('RESOURCES/RESOURCE')
        catinfoid = str(dcatinf.attrib['id'])
        dataset = dcatinf.xpath('DATASET')[0]

        datasetdict = {}
        for key, value in varDataset.items():
            datasetdict[key] = []
            try:
                datasetdict[key].append(dataset.xpath(value)[0])
            except IndexError as ie:
                datasetdict[k].append('&lt;NA&gt;')

        for resource in resources:
            dictcat['retrieval_date'].append(retrievaldate)
            dictcat['cat_info_id'].append(catinfoid)
            for k, v in varDataset.items():
                dictcat[k].append(datasetdict[k][0])
            for k, v in varResource.items():
                try:
                    dictcat[k].append(resource.xpath(v)[0])
                except IndexError as ie:
                    dictcat[k].append('&lt;NA&gt;')

    df = DataFrame(dictcat)
    df.to_xml(processedfile)
    return df

==================================
Welcome to estatjp's Documentation
==================================

.. toctree::
   :maxdepth: 2
   :caption: Contents:

   Home <self>
   Chronicle <chronicle/index>
   Tutorials <tutorials/index>

--------
Overview
--------

[E-Stat](https://www.e-stat.go.jp/en) is a widely used portal site for
accessing Japanese governmental statistical data. Began operation in
2008. e-Stat currently hosts [744 surveys (1,688,550 datasets) in
Japanese](https://www.e-stat.go.jp/stat-search?page=1) from about 30
governmental agencies with [56 surveys (292,856 datasets) available in
English](https://www.e-stat.go.jp/en/stat-search?page=1). These
collections contain 'databases' and files (mainly Excel files). The
'databases' can be accessed via an API. API urls can cover entire
databases or subsets that can be tailored to users' individual needs.

The objective of the `estatjp`` Python
package is to provide access to the e-Stat portal and return datasets in
`pandas.DataFrame`` format.

For example, the e-Stat API returns CSV streams that contain headers
with metadata. These headers interfere with
`pandas.get_csv`. The first release of
estatjp returns a dictionary that contains the header and main table as
separate dataframes.

--------------------
State of the Package
--------------------

Version 0.1.5

This first release contains only one function `estatjp.api.get_csv_data() <autoapi/estatjp/api/index.html#estatjp.api.get_csv_data>`_, which retrieves a CSV stream from e-Stat using a user-supplied API url and returns a [pandas.DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html).

Version 0.2.1

Many datasets on e-Stat are provided in the form of Excel xlsx files. These are in at least 3 formats: conventional cross tabulated format (['unstacked' in pandas terminology](https://pandas.pydata.org/pandas-docs/stable/user_guide/reshaping.html#stack-and-unstack)), column-oriented format (['stacked' in pandas terminology](https://pandas.pydata.org/pandas-docs/stable/user_guide/reshaping.html#stack-and-unstack)), and pivot tables. Version 0.2.1 of estatjp contains modules for read-only access to these 3 formats. These modules were developed against the xlsx files in the [statistics on registered foreign residents that are provided by the Immigration Services Agency](https://www.moj.go.jp/isa/policies/statistics/toukei_ichiran_touroku.html).

-----------
Requirement
-----------

The e-Stat API requires an application ID that can be obtained from the
[E-Stat API](https://www.e-stat.go.jp/api/en) page. Install this ID into
your project by setting your terminal to your project root and running
the following commands:

.. code-block::

   pip install python-dotenv
   dotenv set ESTAT_APP_ID your-app-id

--------------------
Install this package
--------------------

.. code-block::

   pip install estatjp

-------
Example
-------

~~~~~~~~~~~~~~~~~~~~~~~~~~
Also install the following
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block::

   pip install pandas
   pip install dotenv


This example downloads an English dataset, the [Labour Force Survey
Basic Tabulation Whole Japan Monthly table Population of 15 years old
and over by labour force status](https://www.e-stat.go.jp/en/dbview?sid=0003005798). The API url
for that table is assigned to `enurl``
below.

.. code-block:: python

   import pandas
   from dotenv import load_dotenv
   from estatjp import api
   enurl = 'http://api.e-stat.go.jp/rest/3.0/app/getSimpleStatsData?appId=&lang=E&statsDataId=0003005798&metaGetFlg=Y&cntGetFlg=N&explanationGetFlg=Y&annotationGetFlg=Y&sectionHeaderFlg=1&replaceSpChars=0'
   dfs = api.get_csv_data(enurl)
   print(dfs.get('Header'))
   print(dfs.get('Main'))
   print(dfs.get('Description'))

------------
Bibliography
------------

.. include:: ../.pandoc/bibliography.rst


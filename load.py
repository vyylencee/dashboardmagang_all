import pandas as pd
import datetime as dt
import streamlit as st
from zoneinfo import ZoneInfo
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from google.auth.transport.requests import Request
import requests
from io import BytesIO
from urllib.parse import urlsplit,urlunsplit,parse_qsl , urlencode


# waktuUpload = dt.datetime.now(ZoneInfo("Asia/Makassar")).strftime("%Y-%m-%d %H:%M:%S")
# PATH_LOG = "data/log upload.csv"

# credential = Credentials.from_service_account_info(st.secrets["gcp_service_account"], scopes=['https://www.googleapis.com/auth/spreadsheets'])

# SPREADSHEET_ID = '1NZHkw-o3S708dd9Ng_Gwd_lj-VB4bPDVhjqrwySV8lg'
# RANGE_NAME = 'Sheet1'

@st.cache_data(ttl=60)

def load_data(link) :
    parts = urlsplit(link)

    param = dict(parse_qsl(parts.query))
    param['download'] = "1"

    download_url = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(param), parts.fragment))

    response = requests.get(download_url, timeout=60, allow_redirects=True)

    if not response.content.startswith(b'PK'):
        raise ValueError("File bukan dengan format Excel.")

    file = pd.ExcelFile(BytesIO(response.content), engine='openpyxl')

    data = {}

    for sheet in file.sheet_names :
        data[sheet] = pd.read_excel(file, sheet_name=sheet)
        return data






# def save_data_to_google_sheet(data1, data2, data3, sheet1, sheet2, sheet3) :
#     try :
#         credential.refresh(Request())
#         service = build('sheets', 'v4', credentials=credential)
#         sheet = service.spreadsheets()

#         df1 = data1.copy()
#         df2 = data2.copy()
#         df3 = data3.copy()

#         df1 = df1.map(
#             lambda x: x.strftime("%Y-%m-%d")
#             if isinstance(x, (pd.Timestamp, dt.datetime, dt.date))
#             else x
#         )
#         df2 = df2.map(
#             lambda x: x.strftime("%Y-%m-%d")
#             if isinstance(x, (pd.Timestamp, dt.datetime, dt.date))
#             else x
#         )
#         df3 = df3.map(
#             lambda x: x.strftime("%Y-%m-%d")
#             if isinstance(x, (pd.Timestamp, dt.datetime, dt.date))
#             else x
#         )

#         df1 = df1.fillna("")
#         df2 = df2.fillna("")
#         df3 = df3.fillna("")

#         df1 = df1.astype(str)
#         df2 = df2.astype(str)
#         df3 = df3.astype(str)

#         values1 = [df1.columns.tolist()] + df1.values.tolist()
#         values2 = [df2.columns.tolist()] + df2.values.tolist()
#         values3 = [df3.columns.tolist()]  + df3.values.tolist()

#         batch_upload = 2000

#         sheet.values().clear(spreadsheetId=SPREADSHEET_ID, range=f"{sheet1}!A:ZZ").execute()
#         sheet.values().clear(spreadsheetId=SPREADSHEET_ID, range=f"{sheet2}!A:ZZ").execute()
#         sheet.values().clear(spreadsheetId=SPREADSHEET_ID, range=f"{sheet3}!A:ZZ").execute()

#         for a in range (0, len(values1), batch_upload):
#             batch_values1 = values1[a:a + batch_upload]
#             body1 = {
#                 'values': batch_values1
#             }
#             sheet.values().update(
#                 spreadsheetId=SPREADSHEET_ID,
#                 range=f"{sheet1}!A1",
#                 valueInputOption="RAW",
#                 body=body1
#             ).execute()

#         for b in range (0, len(values2), batch_upload):
#             batch_values2 = values2[b:b + batch_upload]
#             body2 = {
#                 'values': batch_values2
#             }
#             sheet.values().update(
#                 spreadsheetId=SPREADSHEET_ID,
#                 range=f"{sheet2}!A1",
#                 valueInputOption="RAW",
#                 body=body2
#             ).execute()

#         for c in range (0, len(values3), batch_upload):
#             batch_values3 = values3[c:c + batch_upload]
#             body3 = {
#                 'values': batch_values3
#             }
#             sheet.values().update(
#                 spreadsheetId=SPREADSHEET_ID,
#                 range=f"{sheet3}!A1",
#                 valueInputOption="RAW",
#                 body=body3
#             ).execute()   


#         body = {
#                 'values': [[waktuUpload, "Sheet Oil Gas", "Sheet WIP", "Sheet Well", "✅ Berhasil"]]
#             }
#         result = sheet.values().append(
#             spreadsheetId=SPREADSHEET_ID,
#             range="log!A2",
#             valueInputOption="RAW",
#             insertDataOption="INSERT_ROWS",
#             body=body
#         ).execute()

#         st.cache_data.clear()
#         return True
#     except Exception as e :
#         st.error(e)

#         body = {
#                 'values': [[waktuUpload, "Sheet Oil Gas", "Sheet WIP", "Sheet Well", "⚠️ Gagal"]]
#             }
#         result = sheet.values().append(
#             spreadsheetId=SPREADSHEET_ID,
#             range="log!A2",
#             valueInputOption="RAW",
#             insertDataOption="INSERT_ROWS",
#             body=body
#         ).execute()
#         st.cache_data.clear()
#         return False

# def load_data (oilgas, wip, well) :
#     try :
#         oilgas.to_csv("data/oilngas.csv", index=False)
#         wip.to_csv("data/wip.csv", index=False)
#         well.to_csv("data/well.csv", index=False)

#         dataLog = pd.DataFrame([{
#             "Waktu Upload" : waktuUpload,
#             "File Production Oil & Gas" : "oilngas.csv",
#             "File WIP" : "wip.csv",
#             "File Well" : "well.csv",
#             "Status" : "✅ Berhasil"
#         }])

#         if os.path.exists(PATH_LOG) :
#             dataLog.to_csv("data/log upload.csv", index=False, mode="a", header=False)
#         else :
#             dataLog.to_csv("data/log upload.csv", index=False, mode="w")
#         return True
#     except Exception as e :
#         dataLog = {
#                     "Waktu Upload" : waktuUpload,
#                     "File Production Oil & Gas" : "-",
#                     "File WIP" : "-",
#                     "File Sales" : "-",
#                     "Status" : "⚠️ Gagal"
#                 }
#         if os.path.exists(PATH_LOG) :
#             dataLog.to_csv("data/log upload.csv", index=False, mode="a", header=False)
#         else :
#             dataLog.to_csv("data/log upload.csv", index=False, mode="w")
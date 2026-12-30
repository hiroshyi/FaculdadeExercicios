from datetime import datetime

def configData (data = datetime.now(), formato = '%d/%m/%y'):
  return f'A data hoje é: {datetime.strftime(data, formato)}'

print (configData())

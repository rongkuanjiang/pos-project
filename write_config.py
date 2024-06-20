import configparser

# Writing to the config file
config = configparser.ConfigParser()

config['DATABASE'] = {
    'Host': '192.168.1.110',
    'Port': '3306',
    'User': 'fei',
    'Password': 'kaka'
}

config['API'] = {
    'URL': 'https://i0o2vpijue.execute-api.ca-central-1.amazonaws.com/prod/sales',
    'Key': 'g0qMbyIIxSap8WpV1CuUC3yWGS3wiM2e26hOMCgP'
}

with open('config.ini', 'w') as configfile:
    config.write(configfile)
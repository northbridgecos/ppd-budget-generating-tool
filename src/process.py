import pandas as pd

def process(input_path, output_path, location, year, census):

    df = pd.read_excel(input_path, header=4)

    df.drop('Total', axis=1, inplace=True)

    valid_accounts = [
        6110.01, 
        6110.02, 
        6110.03, 
        6110.04, 
        6110.50, 
        6110.05, 
        6110.06, 
        6110.07, 
        6110.08, 
        6110.16, 
        6110.09, 
        6110.10, 
        6110.11, 
        6110.12, 
        6110.13, 
        6110.14, 
        6110.15, 
        6110.60, 
        6110.90, 
        6115.10, 
        6115.20, 
        6120.10, 
        6120.20, 
        6120.30, 
        6101.80, 
        6120.42, 
        6120.50, 
        6120.60, 
        6120.70, 
        6120.71, 
        6120.80, 
        6130.10, 
        6130.15, 
        6130.20,  
        6215.10, 
        6215.20, 
        6215.30, 
        6220.10, 
        6220.15, 
        6220.20, 
        6220.24, 
        6220.25, 
        6220.30, 
        6220.35, 
        6220.40, 
        6220.45, 
        6220.50, 
        6220.55, 
        6220.60, 
        6220.65, 
        6220.75, 
        6220.76, 
        6220.80, 
        6220.85, 
        6315.00,
        6315.10, 
        6315.15, 
        6320.15, 
        6320.17, 
        6320.00,
        6320.10, 
        6320.50, 
        6320.90, 
        6520.15, 
        6520.17, 
        6520.20, 
        6620.15, 
        6620.16, 
        6620.17, 
        6620.22, 
        6620.23, 
        6620.24, 
        6620.20, 
        6720.15, 
        6720.16, 
        6720.17, 
        6720.20, 
        6720.22, 
        6720.23, 
        6720.24, 
        6720.25, 
        6720.30, 
        6720.35, 
        6720.90,  
        6420.17, 
        6420.20, 
        6420.40, 
        6820.15, 
        6820.16, 
        6820.17, 
        6820.18, 
        6820.19, 
        6820.21, 
        6820.22, 
        6820.20, 
        6820.25, 
        6820.90, 
        6920.15, 
        6920.16, 
        6920.17, 
        6920.20, 
        6920.25, 
        6920.30, 
        6920.35, 
        6920.36, 
        6920.37, 
        6920.40, 
        6920.90
    ]

    denominators = {
        'Location': location,
        'Census': census,
        'Month': [f'Jan {year}', f'Feb {year}', f'Mar {year}', f'Apr {year}', f'May {year}', f'Jun {year}', f'Jul {year}', f'Aug {year}', f'Sep {year}', f'Oct {year}', f'Nov {year}', f'Dec {year}']
    }

    denominators_df = pd.DataFrame(denominators)

    denominators_df['Days'] = pd.to_datetime(denominators_df['Month'], format='%b %Y').dt.daysinmonth

    denominators_df['Denominator'] = denominators_df['Days'] * denominators_df['Census']

    df.rename(columns={
        'Unnamed: 0': 'Customer GL Account',
        'Unnamed: 1': 'Description'
        }, inplace=True)

    df['Description'] = df['Description'].str.strip()

    df = df[df['Customer GL Account'].isin(valid_accounts)]

    df = df.melt(
        id_vars=['Customer GL Account', 'Description'],
        value_vars= [f'Jan {year}', f'Feb {year}', f'Mar {year}', f'Apr {year}', f'May {year}', f'Jun {year}', f'Jul {year}', f'Aug {year}', f'Sep {year}', f'Oct {year}', f'Nov {year}', f'Dec {year}'],
        var_name='Month',
        value_name='Amount'
    )

    df = pd.merge(df, denominators_df[['Location', 'Month', 'Denominator']], left_on='Month', right_on='Month', how='left')

    df['PPD'] = df['Amount'] / df['Denominator']
    df['PPD'] = df['PPD'].round(2)

    df = df[['Location', 'Month', 'Customer GL Account', 'PPD']]

    df['Month'] = pd.to_datetime(df['Month'], format='%b %Y')
    df['Month'] = df['Month'].dt.strftime('%Y%m')

    df['PPD'] = df['PPD'].map('{:.2f}'.format)
    df['Customer GL Account'] = df['Customer GL Account'].map('{:.2f}'.format)

    df.rename(columns={
        'Location': 'DSSI Location ID*',
        'Month': 'Financial Period*',
        'Customer GL Account': 'Customer GL Account*',
        'PPD': 'PPD Budget Amount*'
        }, inplace=True)

    with pd.ExcelWriter(output_path, engine='xlsxwriter') as writer:
        df.to_excel(writer, sheet_name='DSSI PPD Budgets', header=False, index=False, startrow=1)

        workbook = writer.book
        worksheet = writer.sheets['DSSI PPD Budgets']

        header_format = workbook.add_format({
            'bold': True,
            'border': 0
        })

        for col_num, value in enumerate(df.columns.values):
            worksheet.write(0, col_num, value, header_format)

        worksheet.set_column('A:D', 20)

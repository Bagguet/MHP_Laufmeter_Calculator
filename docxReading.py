import docx

def read_docx(filename):
    doc = docx.Document(filename)
    allPositions = []
    result = ""
    for i, table in enumerate(doc.tables):
        if i == 0:
            continue
        print(f"--- Tabela {i} ---")
        for i,row in enumerate(table.rows):
            if i == 0:
                continue
            try:
                row_data = [cell.text for cell in row.cells]
                amount=int(row_data[4]) 
                length=row_data[2][0:4].replace(",", ".")
                symbol=row_data[1][0:4]
                try:
                    length=float(length)
                    laufemeter = amount * length
                    allPositions.append({"symbol": symbol, "laufemeter": laufemeter})
                except:
                    print(f"Kliny: {row_data}")
                    symbol=row_data[1]
                    allPositions.append({"symbol": symbol, "laufemeter": amount})

            except:
                print(f"Error in: {row_data}")
    total_laufemeter = {}
    for item in allPositions:
        symbol = item['symbol']
        laufemeter_val = item['laufemeter']
        total_laufemeter[symbol] = total_laufemeter.get(symbol, 0) + laufemeter_val
    for item in total_laufemeter:
        symbol = item
        laufemeter_val = total_laufemeter[item]   
        result += f"{symbol}: {round(laufemeter_val, 2)}\n"
    return result
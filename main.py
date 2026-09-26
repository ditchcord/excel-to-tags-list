#
# J Wells - wellsjason543 at gmail dot com - jwellsuhhuh (Discord)
#

import csv
from os.path import isfile
from datetime import datetime

def getFilename(prompt: str) -> str:
    while True:
        filename = input(f'\n{prompt}')
        print()

        if not filename.endswith('.txt'): filename += '.txt'
        if not filename.startswith('private/'): filename = 'private/' + filename

        filename = f'{filename}'
        if not isfile(filename):
            print("Invalid file name. File must be in 'private' folder.")
            continue
        
        return filename

def main():
    # get file and extract data
    excelData = getFilename('Excel Data Filename: ')
    with open(excelData) as file:
        lines: list[str] = file.read().splitlines()

    # turn the lines into 2d list of tags
    tagsList: list[list[str]] = []
    for line in lines:
        line = line.strip()
        line = line.replace('\t\t','\t')
        tagsList.append(line.split('\t'))

    # export to new file
    dateTimeNow = datetime.today().strftime('%Y-%m-%d %H:%M:%S')

    with open(f'private/{dateTimeNow}.txt', 'w') as file:
            csvWriter = csv.writer(file,delimiter=',')
            csvWriter.writerows(tagsList)

if __name__ == "__main__":
    main()

        
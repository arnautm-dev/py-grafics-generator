This Python complete project creates a grafic from an Excel sheet. It's in **Catalan**, but it's easily modificable. You can create a linear and a bar grafic.

<img width="500" height="" alt="image" src="https://github.com/user-attachments/assets/2a8a9b22-5ee4-41dc-8f89-8a80439282ef" />
<img width="500" height="" alt="image" src="https://github.com/user-attachments/assets/bcde471f-cffa-4a42-ac10-3454fc194dfd" />



## Requirements
The ```.xlsx``` file must have a sheet named **Dades** with two columns: one named _Data_ and another called _Valor_.

### Example
<img width="477" height="803" alt="image" src="https://github.com/user-attachments/assets/30676cb5-1999-4144-8a5a-cdf49ab43cb0" />


| Data         | Valor        |
|--------------|--------------|
|2026-01-01    |25            |
|2026-01-02    |12            |
|2026-01-03    |20            |

## Structure
This is the project's structure:
```
py-grafics-generator/
│
├── main.py
│
├── gui/
│   ├── __init__.py
│   └── app.py
│
├── data/
│   ├── __init__.py
│   ├── loader.py
│   └── validator.py
│
├── charts/
│   ├── __init__.py
│   └── plotter.py
│
└── examples/
    └── Dades.xlsx
```
The project includes an example worksheet.

## Libraries
The Python pip libraries that are used in that project are:

- pandas
- matplotlib
- openpyxl

To install them, execute ```py -m pip install pandas matplotlib openpyxl``` in Windows 11 CMD.

## View the work
To save it localy, you can download the newest version at GitHub. It was parcially made by Artificial Intelligence.

Python Grafics Generator by <a href="https://arnautm-dev.netlify.app">Arnau TM.</a> is marked <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0 Universal</a><img src="https://mirrors.creativecommons.org/presskit/icons/cc.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;"><img src="https://mirrors.creativecommons.org/presskit/icons/zero.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;">

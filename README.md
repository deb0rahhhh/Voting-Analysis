# UK 2024 General Election: Voting Analysis

An individual first-year university project in Python, completed between October and December 2024. It is a menu-driven program for looking up MPs and constituencies from the UK general election of 4 July 2024.

## Problem
The election results come as a table of 650 rows and 30 columns, which is slow to search by eye. I wanted someone to be able to type in an MP or constituency and get the key details straight away.

## Data
`FullDataFor2024.csv` has one row for each of the 650 constituencies. The program uses the MP's name, gender and party, the constituency, region and country, and the number of valid votes.

## Approach
- Read the CSV with Python's `csv` module
- Designed two classes, `MP` and `Constituency`, to hold the data and the calculations
- Stored constituencies in a dictionary so each can be found by name
- Built menus that respond to invalid choices instead of crashing
- Drew use case and class diagrams, then tested against a table of expected and actual results

## Results
The program can:
- find an MP by first and last name
- list every MP from the same party or the same country
- show a constituency's region, country, valid votes and MP

Example:

```text
Found MP: Kirsty Blackman | Gender: Female | Party: SNP | Votes: 42095 | Country: Scotland | Region: Scotland
```

My first MP and constituency searches failed in testing. I fixed the faults and both passed when retested. The full test table is in the documentation.

## Tech stack
Python (standard library only), Git

## What's in this repo
- `userpage2.py`: the program
- `FullDataFor2024.csv`: the election data
- `Documentation (1).pdf`: design diagrams, test table and my critique

## How to run
You need Python 3. There is nothing else to install.

```bash
git clone https://github.com/deb0rahhhh/Voting-Analysis.git
cd Voting-Analysis
python userpage2.py
```

Constituency names must match the data exactly, including capital letters. MP names can be in any case.

## Limitations
- "Votes" means all valid votes cast in the constituency, not votes for that MP. The documentation describes this incorrectly.
- Each constituency has one MP, so its average, highest and lowest figures are always the same. Grouping by region or country would be more useful.
- Results can't be saved to a file.

## Reflection
Reading the CSV correctly was the hardest part, and getting it working was a big step for me. I also realised during my last test that my statistics were grouped at the wrong level. Next time I would plan in clear phases and leave more time for testing. I would also use pandas and matplotlib to compare results across regions and show them as charts.

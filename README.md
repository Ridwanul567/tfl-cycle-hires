# TFL Cycle Hires

## Data Files Downloaded

From 1st Feb 2026 to 31st May 2026:

- 437JourneyDataExtract01Feb2026-14Feb2026.csv
- 438JourneyDataExtract15Feb2026-28Feb2026.csv
- 439JourneyDataExtract01Mar2026-15Mar2026.csv
- 440JourneyDataExtract15Mar2026-31Mar2026.csv
- 441JourneyDataExtract01Apr2026-15Apr2026.csv
- 442JourneyDataExtract16Apr2026-30Apr2026.csv
- 443JourneyDataExtract01May2026-16May2026.csv
- 444JourneyDataExtract17May2026-31May2026.csv

## Data Format

- Number: int
- Start date: date - m/d/yyyy HH:MM:SS PM
- Start station number: int? - some numbers start with ' e.g. '001049, 300210
- Start station: str - formatted as ???, ??? e.g. Whitehall Place, Strand
- End date: date - m/d/yyyy HH:MM:SS PM
- End station number: int? - some numbers start with ' e.g. '001049, 300210
- End station: str - formatted as ???, ??? e.g. Whitehall Place, Strand
- Bike number: int
- Bike model: str - all CAPITALISED
- Total duration: str - formatted as ??m ??s e.g. 12m 32s
- Total duration (ms): int

This data format was followed for CSV files from Feb 2026 to May 2026 (across 8 files).

## Data Issues for 2022 to 2026 files

### Difference between Columns
##### 2022 -> 2026
##### Columns Renamed
- Rental Id : Number
- Start Date: Start date
- End Date: End date
- StartStation Name: Start station
- EndStation Name: End station
- StartStation Id : Start station number
- EndStation Id : End station number
- Bike Id: Bike number
- Duration : Total duration / Total duration (ms) ?

##### New Columns

- : Bike model

##### Rental Id : Number
Values seem consistent.

##### Dates

2022 uses template dd/mm/yyyy HH:MM e.g. 08/05/2022 20:20. <br>
2026 uses template yyyy-mm-dd HH:MM e.g. 2026-02-14 23:58. 

##### Station Names
Values seem consistent.

##### Station IDs

2022 has maximum length 3 digit ids.<br>
2026 uses consistent 6-digit ids, typically starting with 000.

##### Bike IDs

2022 has 1-5 digit ids ranging from 5 to 23053.<br>
2026 uses consistent 5-digit ids ranging from 00004 to 90906.

##### Duration

2022 has general columns 'Duration' which seems to be measuring duration in seconds e.g. 1500.<br>
2026 has 2 seperate columns for duration, one as a string in format such as 12m 30s, 5m 4s.
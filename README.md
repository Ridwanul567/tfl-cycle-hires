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

## Silver Stage - Data Issues for 2022, 2026 files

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

## Cleaning Rules

### New Columns

- rental_id
- start_date
- end_date
- start_station
- end_station
- bike_id
- duration_mins 
- bike_model

station_id/number columns were dropped given all stations were uniquely determined by their names.

#### Removing Repeated Rows

No rows have a repeated rental_id. So, no repeated rows need removing.

#### Removing Nulls

No data had null other than the bike_model column. Thus, no data was removed due to it being null.

#### Adding in bike_model to 2022 data using 2026 data

25394 rows had bike_model updated from null.

#### Removing hires with 0 duration (< 30s) - DROP

15938 rows removed.  
We are analysing journeys rather than economically how many hires are made. Hires with 0 duration are split into hires with different stations from start to end and those that have the same stations. Those with different stations are suspected to have incorrectly recorded the duration (seemingly impossible to travel that distance). This was 20 hires. The other hires are deemed as not journeys and irrelevant for the analysis.

#### Removing hires to and from the same station under 5 minutes duration - DROP

17418 rows removed.  
These hires were similarly neglected given they are likely either one of 3 causes for these hires. The first is mistaken data, the second is a short joy ride and the third is a customer which hired to only change their mind before departing. Thus, these are sensibly removed given they are not journeys.

#### Removing hires with large duration (> 8 hrs) - DROP

3947 rows removed.  
Some hires have extensively too large a duration for a standard tfl bike hire. The largest being ~52 days long. Consequently, suggesting that the highest duration a person can sensibly hire a tfl bike is 8 hours for a day activity, any data with duration greater than 8 hours is removed.

## Gold Stage - Answering Stakeholder Questions

#### What data quality problems did you find, and how did you handle each one?

Answered in Silver Stage

#### How many rows did you drop or fix at each stage, and why?

Answered in Silver Stage

#### What would need to change to load next month's files?

Ideally, nothing unless next month's file changes from previous 2026 files.


## Silver - Expectations

- **required_id** - rental_id IS NOT NULL or ON VIOLATION FAIL UPDATE - all data requires a rental_id otherwise the data may be corrupted/invalid
- **minimum_duration** - duration_mins > 0 ON VIOLATION DROP ROW - journeys must have a positive time duration (>30s)
- **valid_dates** - end_date > start_date AND current_date >= end_date ON VIOLATION DROP ROW - a journey must end later than it started but, not after the current time.
- **valid_station_names** - start_station IS NOT NULL AND end_station IS NOT NULL ON VIOLATION DROP ROW - station names are required to define a journey
- **valid_bike_id** - bike_id IS NOT NULL ON VIOLATION DROP ROW - we should know which bike a journey used for a valid journey
- **invalid_journey** - start_station != end_station OR duration_mins > 5 ON VIOLATION DROP ROW - journeys between the same station can't be 5 mins or less (not really a journey/joyride, more expected to be a mistake)
- **maximum_duration** - duration_mins <= 480 ON VIOLATION DROP ROW - Journeys greater than 8hrs long suggest a problem occured during the journey (bike left elsewhere/accident)

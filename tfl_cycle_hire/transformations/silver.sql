CREATE OR REFRESH MATERIALIZED VIEW tfl_lakehouse.silver_journeys
TBLPROPERTIES (
  'quality' = 'silver',
  'delta.columnMapping.mode' = 'name',
  'delta.minReaderVersion' = '2', -- required for custom column names
  'delta.minWriterVersion' = '5' -- required for custom column names
)
AS
SELECT IFNULL(`Number`, `Rental Id`) AS `rental_id`,
COALESCE(TRY_TO_TIMESTAMP(`End Date`, 'dd/MM/yyyy HH:mm'), TRY_TO_TIMESTAMP(JSON_VALUE(_rescued_data, '$["End date"]'), 'yyyy-MM-dd HH:mm')) AS `end_date`,
COALESCE(TRY_TO_TIMESTAMP(`Start Date`, 'dd/MM/yyyy HH:mm'), TRY_TO_TIMESTAMP(JSON_VALUE(_rescued_data, '$["Start date"]'), 'yyyy-MM-dd HH:mm')) AS `start_date`,
INITCAP(TRIM(IFNULL(`Start station`, `StartStation Name`))) AS `start_station`,
INITCAP(TRIM(IFNULL(`End station`, `EndStation Name`))) AS `end_station`,
LPAD(IFNULL(`Bike Id`, `Bike number`), 5, '0') AS `bike_id`,
CAST(ROUND(IFNULL(CAST(`Duration` AS FLOAT) / 60, CAST(`Total Duration (ms)` AS FLOAT) / 60000), 0) AS INT) AS `duration_mins`,
TRIM(`Bike model`) AS `bike_model`
FROM tfl_lakehouse.bronze_journeys;
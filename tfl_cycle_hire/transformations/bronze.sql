CREATE OR REFRESH STREAMING TABLE tfl_lakehouse.bronze_journeys
TBLPROPERTIES (
  'quality' = 'bronze',
  'delta.columnMapping.mode' = 'name',
  'delta.minReaderVersion' = '2', -- required for custom column names
  'delta.minWriterVersion' = '5' -- required for custom column names
)
AS
SELECT *,
  current_timestamp() AS ingested_at,
  _metadata.file_name AS source_file
FROM STREAM read_files('${source}', format => 'CSV');
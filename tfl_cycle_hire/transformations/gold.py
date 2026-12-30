from pyspark import pipelines as dp
from pyspark.sql import functions as F


# Daily Hires
@dp.materialized_view(
    name="gold_daily_hires",
    table_properties={"quality": "gold"},
)
def gold_daily_hires():
    journeys = spark.read.table("tfl_lakehouse.silver_journeys")
    return (journeys.groupBy(F.to_date("start_date").alias("date"))
            .agg(F.count("rental_id").alias("no_hires"), F.round(F.avg("duration_mins"), 0).cast("integer").alias("avg_duration")))


# Monthly Station Activity
@dp.materialized_view(
    name="gold_station_activity",
    table_properties={"quality": "gold"},
)
def gold_station_activity():
    journeys = spark.read.table("tfl_lakehouse.silver_journeys")
    gold_station_activity_start = (journeys.groupBy("start_station")
                                   .agg((F.count("rental_id") / F.countDistinct(F.date_format("start_date", "yyyy-MM"))).alias("avg_monthly_hires_start")))

    gold_station_activity_end = (journeys.groupBy("end_station")
                                 .agg((F.count("rental_id") / F.countDistinct(F.date_format("end_date", "yyyy-MM"))).alias("avg_monthly_hires_end")))

    joined = gold_station_activity_start.join(gold_station_activity_end,
                                              gold_station_activity_start.start_station == gold_station_activity_end.end_station)

    joined = joined.drop("end_station")
    joined = joined.withColumn("avg_monthly_hires_start", F.round(joined.avg_monthly_hires_start, 0))
    joined = joined.withColumn("avg_monthly_hires_end", F.round(joined.avg_monthly_hires_end, 0))
    joined = joined.withColumnRenamed("start_station", "station")
    return joined.sort("avg_monthly_hires_start", ascending=False)


# Most Popular Routes
@dp.materialized_view(
    name="gold_popular_routes",
    table_properties={"quality": "gold"},
)
def gold_popular_routes():
    journeys = spark.read.table("tfl_lakehouse.silver_journeys")
    return (journeys.groupBy("start_station", "end_station")
            .agg(F.count("rental_id").alias("no_hires"),
                 F.round(F.avg("duration_mins"), 0).cast("integer").alias("avg_duration")))
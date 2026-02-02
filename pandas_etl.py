import pandas as pd
from pathlib import Path
from typing import Tuple

def run_etl(base: str | Path = None, output_subdir: str = 'processed_data_pandas') -> Tuple[pd.DataFrame, Path]:
    """Run the ETL and return (validated_df, output_file_path).

    Parameters:
    - base: base directory for the project. Defaults to the script parent directory.
    - output_subdir: subdirectory under `output/` where Parquet will be written.
    """
    base = Path(base) if base is not None else Path(__file__).parent

    gps = pd.read_csv(base / 'data' / 'drone_gps.csv')
    sensor = pd.read_csv(base / 'data' / 'drone_sensor.csv')

    # Clean
    gps_clean = gps.drop_duplicates().dropna(subset=['latitude', 'longitude'])
    sensor_clean = sensor.drop_duplicates()

    # Join
    joined = pd.merge(gps_clean, sensor_clean, on=['drone_id', 'timestamp'], how='inner')

    # Validate
    validated = joined[joined['battery'] > 20]

    # Output
    out_dir = base / 'output' / output_subdir
    out_dir.mkdir(parents=True, exist_ok=True)

    out_file = out_dir / 'part-000.parquet'
    validated.to_parquet(out_file, index=False)

    return validated, out_file


if __name__ == '__main__':
    df, out_file = run_etl()
    print(f'Wrote {out_file}')
    print('\nPreview:')
    if not df.empty:
        print(df.head().to_string(index=False))
    else:
        print('No rows after validation')

    print('\nOutput files:')
    for p in sorted(Path(out_file).parent.glob('*')):
        print(p.name)

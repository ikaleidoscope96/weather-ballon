import numpy as np
import os
import pandas as pd

csvs_created = 1
def create_csv(dp: dict[str, np.ndarray]) -> None:
    data_path = './csv'
    os.makedirs(data_path, exist_ok=True)

    df = pd.DataFrame(dp)
    df.columns = [
        'Time (EST)',
        'Temperature W1 (C)',
        'Temperature BME280 (C)',
        'Humidity (%)',
        'Pressure (hPa)',
        'Altitude (m)'
    ]

    global csvs_created
    df.to_csv(f"{data_path}/flight-data_{csvs_created}.csv", index=False)
    csvs_created = csvs_created + 1

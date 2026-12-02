import pandas as pd

from common import RAW_DIR, fetch, get_api_key, setup_logging

NAME = "wmata_stations"
URL = "https://api.wmata.com/Rail.svc/json/jStations"


def main():
    logger = setup_logging(NAME)

    response = fetch(
        URL, logger, headers={"api_key": get_api_key()}
    )

    data = response.json()["Stations"]
    df = pd.json_normalize(data)

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    path = RAW_DIR / "wmata_stations.csv"
    df.to_csv(path, index=False)

    logger.info("Saved %d records to %s", len(df), path.name)

    print(df.head())
    print("Shape:", df.shape)


if __name__ == "__main__":
    main()
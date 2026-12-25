from .data import getData

def main() -> None:
        data = getData();
        print(data.head())
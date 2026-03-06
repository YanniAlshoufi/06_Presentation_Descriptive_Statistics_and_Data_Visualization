import pandas as pd


def main():
    data = pd.read_csv("wines_SPA.csv")
    print(data.sample(10))



if __name__ == "__main__":
    main()

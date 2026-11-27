import pandas as pd

from data_access import csv_to_db, query_execution
from pie_chart import pie_chart

from my_train_test_split import my_train_test_split

# ====================================================================================


def main() -> None:
    """train_test_split"""

    try:
        if not csv_to_db(
            csv_file="config/data.csv",
            table_name="data"
        ):
            raise TypeError("Failed to load data!")

        # --------------------------------------------

        sql_query = "SELECT * FROM data;"
        if (data := query_execution(sql_query)).empty:
            raise TypeError("Failed to execute SQL query!")

        # Convert target from text to numbers
        data["knight"] = data["knight"].map({
            "Jedi": 1,
            "Sith": 0
        })

        print("\n=== Data ===")
        print(data.head())

        # --------------------------------------------

        X = data.iloc[:, :-1]
        y = data.iloc[:, -1]

        result = my_train_test_split(
            X, y,
            test_size=0.2,
            train_size=None,
            random_state=42,
            shuffle=True,
            stratify=y
        )
        if not result:
            return

        X_train, X_test, y_train, y_test = result

        train_df = pd.concat([X_train, y_train.rename(y.name)], axis=1)
        test_df = pd.concat([X_test, y_test.rename(y.name)], axis=1)

        # --------------------------------------------

        pie_chart(pd.DataFrame({
            "dataset": ["Training", "Testing"],
            "samples": [
                train_df.shape[0],
                test_df.shape[0],
            ]
        }))

    except Exception as e:
        print(f"Error [main()]: {e}")


if __name__ == "__main__":
    main()

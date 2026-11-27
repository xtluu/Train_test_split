import pandas as pd
from sklearn import datasets
from sklearn.model_selection import train_test_split

from my_train_test_split import my_train_test_split


def compare_split(
    X: pd.DataFrame,
    y: pd.Series,
    *,
    test_size=None,
    train_size=None,
    random_state=None,
    shuffle=True,
    stratify=None,
) -> None:
    """Compare sklearn train_test_split with my_train_test_split."""

    sklearn_result = train_test_split(
        X,
        y,
        test_size=test_size,
        train_size=train_size,
        random_state=random_state,
        shuffle=shuffle,
        stratify=stratify,
    )

    my_result = my_train_test_split(
        X,
        y,
        test_size=test_size,
        train_size=train_size,
        random_state=random_state,
        shuffle=shuffle,
        stratify=stratify,
    )

    names = [
        "X_train",
        "X_test",
        "y_train",
        "y_test",
    ]

    print("---------------------------------------------------------")
    print(
        f"test_size={test_size}, "
        f"train_size={train_size}, "
        f"random_state={random_state}, "
        f"shuffle={shuffle}, "
        f"stratify={'yes' if stratify is not None else 'no'}"
    )
    print("---------------------------------------------------------")

    all_equal = True

    for name, expected, actual in zip(names, sklearn_result, my_result):
        try:
            if isinstance(expected, pd.DataFrame):
                pd.testing.assert_frame_equal(expected, actual)
            else:
                pd.testing.assert_series_equal(expected, actual)

            print(f"✓ {name}: OK")

        except AssertionError as e:
            all_equal = False
            print(f"✗ {name}: DIFFERENT")
            print(e)

    if all_equal:
        print("RESULT: ✓ PASS")
    else:
        print("RESULT: ✗ FAIL")


def main() -> None:
    iris = datasets.load_iris(as_frame=True)

    X: pd.DataFrame = iris["data"]
    y: pd.Series = iris["target"]

    print("\n=========================================================")
    print("Testing my_train_test_split")
    print("=========================================================")

    # ---------------------------------------------------------
    # test_size
    # ---------------------------------------------------------

    compare_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
    )

    compare_split(
        X,
        y,
        test_size=0.33,
        random_state=42,
    )

    compare_split(
        X,
        y,
        test_size=10,
        random_state=42,
    )

    # ---------------------------------------------------------
    # train_size
    # ---------------------------------------------------------

    compare_split(
        X,
        y,
        train_size=0.7,
        random_state=42,
    )

    compare_split(
        X,
        y,
        train_size=0.5,
        random_state=42,
    )

    compare_split(
        X,
        y,
        train_size=50,
        random_state=42,
    )

    # ---------------------------------------------------------
    # test_size + train_size
    # ---------------------------------------------------------

    compare_split(
        X,
        y,
        test_size=0.2,
        train_size=0.7,
        random_state=42,
    )

    compare_split(
        X,
        y,
        test_size=0.3,
        train_size=0.5,
        random_state=123,
    )

    # ---------------------------------------------------------
    # random_state
    # ---------------------------------------------------------

    compare_split(
        X,
        y,
        test_size=0.33,
        random_state=0,
    )

    compare_split(
        X,
        y,
        test_size=0.33,
        random_state=1,
    )

    compare_split(
        X,
        y,
        test_size=0.33,
        random_state=42,
    )

    compare_split(
        X,
        y,
        test_size=0.33,
        random_state=123,
    )

    # ---------------------------------------------------------
    # shuffle
    # ---------------------------------------------------------

    compare_split(
        X,
        y,
        test_size=0.33,
        random_state=42,
        shuffle=True,
    )

    compare_split(
        X,
        y,
        test_size=0.33,
        random_state=42,
        shuffle=False,
    )

    # ---------------------------------------------------------
    # stratify
    # ---------------------------------------------------------

    compare_split(
        X,
        y,
        test_size=0.33,
        random_state=42,
        stratify=y,
    )

    compare_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    # ---------------------------------------------------------
    # Combined tests
    # ---------------------------------------------------------

    compare_split(
        X,
        y,
        test_size=0.2,
        train_size=0.7,
        random_state=42,
        shuffle=True,
        stratify=y,
    )

    compare_split(
        X,
        y,
        test_size=0.3,
        train_size=0.5,
        random_state=123,
        shuffle=True,
        stratify=y,
    )


if __name__ == "__main__":
    main()

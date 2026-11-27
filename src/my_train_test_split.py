import pandas as pd
import numpy as np
import math

# ========================================================================================================


def validate_parameters(
    X: pd.DataFrame,
    y: pd.Series,
    test_size=None,
    train_size=None,
    random_state=None,
    shuffle=True,
    stratify=None
) -> bool:
    """Validate the parameters for a train/test split."""

    try:
        # X
        if not isinstance(X, pd.DataFrame):
            raise TypeError("X must be a pandas DataFrame")

        # y
        if not isinstance(y, pd.Series):
            raise TypeError("y must be a pandas Series")

        # X and y
        if X.shape[0] != len(y):
            raise ValueError("X and y must have the same number of samples")

        # test_size
        if test_size is not None:
            if isinstance(test_size, bool):
                raise TypeError("test_size must be an int, float, or None")

            if isinstance(test_size, int):
                if not 0 <= test_size <= 100:
                    raise ValueError("test_size must be between 0 and 100")

            elif isinstance(test_size, float):
                if not 0.0 <= test_size <= 1.0:
                    raise ValueError("test_size must be between 0.0 and 1.0")

            else:
                raise TypeError("test_size must be an int, float, or None")

        # train_size
        if train_size is not None:
            if isinstance(train_size, bool):
                raise TypeError("train_size must be an int, float, or None")

            if isinstance(train_size, int):
                if not 0 <= train_size <= 100:
                    raise ValueError("train_size must be between 0 and 100")

            elif isinstance(train_size, float):
                if not 0.0 <= train_size <= 1.0:
                    raise ValueError("train_size must be between 0.0 and 1.0")

            else:
                raise TypeError("train_size must be an int, float, or None")

        # test_size + train_size
        if test_size is not None and train_size is not None:
            test = (
                test_size / 100
                if isinstance(test_size, int)
                else test_size
            )
            train = (
                train_size / 100
                if isinstance(train_size, int)
                else train_size
            )

            if test + train != 1.0:
                raise ValueError("test_size and train_size must sum to 100%")

        # random_state
        if random_state is not None:
            if (
                isinstance(random_state, bool)
                or not isinstance(random_state, int)
            ):
                raise TypeError("random_state must be an int or None")

            if not 0 <= random_state <= 2**32 - 1:
                raise ValueError(
                    "random_state must be between 0 and 2**32 - 1"
                )

        # shuffle
        if shuffle is not None and not isinstance(shuffle, bool):
            raise TypeError("shuffle must be a bool or None")

        # stratify
        if stratify is not None:

            if not shuffle:
                raise TypeError(
                    "Stratified train/test split is " +
                    "not implemented for shuffle=False"
                )

            if not isinstance(stratify, pd.Series):
                raise TypeError("stratify must be a numpy array or None")

            if len(stratify) != len(y):
                raise ValueError("stratify and y must have the same length")

        return True

    except (TypeError, ValueError) as e:
        print(f"Error [validate_parameters()]: {e}")

    return False

# ========================================================================================================


def define_split_sizes(
    y: pd.Series,
    test_size=None,
    train_size=None
) -> list:
    """Define the train and test split sizes."""

    try:
        n_samples = len(y)
        n_test, n_train = 0.0, 0.0

        if test_size is None and train_size is None:
            n_test = int(math.ceil(n_samples * 0.25))
            n_train = n_samples - n_test

        elif test_size is None:

            if isinstance(train_size, int):
                n_train = train_size
                n_test = n_samples - n_train

            else:
                n_train = int(math.floor(n_samples * train_size))
                n_test = n_samples - n_train

        elif isinstance(test_size, int):
            n_test = test_size
            n_train = n_samples - n_test

        else:
            n_test = int(math.ceil(n_samples * test_size))
            n_train = n_samples - n_test

        return [n_test, n_train]

    except Exception as e:
        print(f"Error [define_split_sizes()]: {e}")

    return []

# ========================================================================================================


def approximate_mode(
    rng: np.random.mtrand.RandomState,
    class_counts: np.ndarray,
    n_samples: int,
) -> np.ndarray:
    """Distributes the data among the different classes."""

    try:
        proportion = class_counts / class_counts.sum()
        continuous = proportion * n_samples

        floored = np.floor(continuous)
        need_to_add = int(n_samples - floored.sum())

        if need_to_add <= 0:
            return floored.astype(int)

        remainder = continuous - floored
        unique_remainder = np.unique(remainder)
        values = np.sort(unique_remainder)[::-1]

        for value in values:
            candidate = np.where(remainder == value)[0]

            add_now = min(len(candidate), need_to_add)
            if add_now == 0:
                continue

            selected = rng.choice(candidate, size=add_now, replace=False)

            floored[selected] += 1
            need_to_add -= add_now

            if need_to_add == 0:
                break

        return floored.astype(int)

    except Exception as e:
        print(f"Error [approximate_mode()]: {e}")

    return np.array([])


# ========================================================================================================


def split_with_stratify(
    df: pd.DataFrame,
    split_sizes: list,
    random_state=None,
    shuffle=True,
    stratify=None
) -> list:
    """Split the data while preserving class proportions."""

    try:
        rng = np.random.RandomState(random_state)

        train_indices = []
        test_indices = []

        n_test, n_train = split_sizes

        unique_classes = stratify.unique()

        class_counts = np.array([
            (stratify == label).sum()
            for label in unique_classes
        ])

        class_indices = [
            np.where(stratify == label)[0]
            for label in unique_classes
        ]

        n_train_per_class = approximate_mode(rng, class_counts, n_train)
        # n_test_per_class = class_counts - n_train_per_class

        for class_id in range(len(unique_classes)):
            indices = class_indices[class_id]

            permutation = rng.permutation(len(indices))
            shuffled_indices = indices[permutation]

            # ------------------------------------------------------------

            limit = n_train_per_class[class_id]

            class_train_indices = shuffled_indices[:limit]
            class_test_indices = shuffled_indices[limit:]

            # ------------------------------------------------------------

            train_indices.extend(class_train_indices)
            test_indices.extend(class_test_indices)

        train_indices = rng.permutation(train_indices)
        test_indices = rng.permutation(test_indices)

        train_df = df.iloc[train_indices]
        test_df = df.iloc[test_indices]

        return [train_df, test_df]

    except Exception as e:
        print(f"Error [split_with_stratify()]: {e}")

    return []

# ========================================================================================================


def split_data(
    df: pd.DataFrame,
    split_sizes: list,
    random_state=None,
    shuffle=True,
    stratify=None
) -> list:
    """Split the data into training and test sets."""

    try:
        if stratify is not None:
            return split_with_stratify(
                df, split_sizes, random_state, shuffle, stratify
            )

        elif shuffle:
            limit = split_sizes[0]
            shuffled_df = df.sample(
                frac=1.0,
                random_state=random_state
            )
            return [
                shuffled_df.iloc[limit:, :],
                shuffled_df.iloc[:limit, :]
            ]

        else:
            limit = split_sizes[1]
            return [
                df.iloc[:limit, :],
                df.iloc[limit:, :]
            ]

    except Exception as e:
        print(f"Error [split_data()]: {e}")

    return []

# ========================================================================================================


def my_train_test_split(
    X: pd.DataFrame,
    y: pd.Series,
    test_size=None,
    train_size=None,
    random_state=None,
    shuffle=True,
    stratify=None
) -> list:
    """Split arrays or matrices into random train and test subsets."""

    try:
        if not validate_parameters(
            X, y,
            test_size,
            train_size,
            random_state,
            shuffle,
            stratify
        ):
            return []

        # ------------------------------------------------------------

        df = X.copy()
        df["target"] = y

        # ------------------------------------------------------------

        split_sizes = define_split_sizes(y, test_size, train_size)

        # ------------------------------------------------------------

        if not (r_split := split_data(
            df, split_sizes, random_state, shuffle, stratify
        )):
            return []
        df1, df2 = r_split

        # ------------------------------------------------------------

        X_train = df1.iloc[:, :-1]
        X_test = df2.iloc[:, :-1]

        y_train = df1.iloc[:, -1]
        y_test = df2.iloc[:, -1]

        return [X_train, X_test, y_train, y_test]

    except Exception as e:
        print(f"Error [my_train_test_split()]: {e}")

    return []

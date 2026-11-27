# train_test_split

The `train_test_split()` function allows you to split a dataset into two subsets:

1. **Training set**
2. **Testing set**

<div align="center">
  <img src="img/img0.png" style="width:600px; height:auto;"/>
</div>

---

## 📖 Table of Contents

* [Overview](#-overview)
* [Why Use It?](#-why-use-it)
* [Internal Workflow](#️-internal-workflow)
* [How Is the Data Split?](#-how-is-the-data-split)
* [The stratify Parameter](#️-the-stratify-parameter)
* [Prerequisites](#-prerequisites)
* [Execution](#-execution)
* [Documentation](#-documentation)
* [Cleanup](#-cleanup)

---

## 📊 Overview

This project aims to reimplement a simplified version of the `train_test_split()` function from the **Scikit-learn** library using Python and NumPy, in order to understand how it works and the logic behind randomly splitting a dataset into two subsets:

- **Training set**: used to train the model.
- **Testing set**: used to evaluate its performance on new data.

### ✨ Key Features

* Understand how `train_test_split()` works.
* Study the impact of the `random_state` and `stratify` parameters.
* Understand how data distribution affects model performance (Underfitting / Overfitting).

---

## 🤔 Why Use It?

<div align="center">
  <img src="img/img1.png" style="width:600px; height:auto;"/>
</div>

Because if the data is not properly split before training a machine learning model, two problems may arise:

**1. Overfitting:**
- The model achieves very good performance on the training data but poor performance on the testing data.
- It loses its ability to generalize and make reliable predictions on new data.
- It learns the training data too precisely, including its specific characteristics and noise.

**2. Underfitting:**
- The model performs poorly on both the training and testing data.
- It fails to learn enough to make accurate predictions on new data.
- It cannot properly capture the relationships and patterns present in the training data.

---

## ⚙️ Internal Workflow

<div align="center">
  <img src="img/img2.png" style="width:600px; height:auto;"/>
</div>

We can simplify the internal workflow of `train_test_split()` into six main steps:

**1. Checking the fundamental parameters**

- Check whether the provided parameters are valid and compatible with each other to prevent errors during program execution.

**2. Calculating the number of samples**

- Determine the total number of available samples.
- Calculate the number of samples to assign to the training and testing sets based on the `test_size` and `train_size` parameters.

**3. Stratifying the samples (optional, using the `stratify` parameter)**

- Preserve the proportion of different classes in the training and testing sets.
- This ensures a similar class distribution across both sets, whenever possible.

**4. Shuffling the samples (optional, using the `shuffle` parameter)**

- Randomly shuffle the samples before splitting them.
- Prevent the data from always retaining its original order.

**5. Splitting the data (Split)**

- Divide the data into two subsets: training and testing.
- Respect the proportions defined by the `test_size` and `train_size` parameters.

**6. Returning the results (Return)**

- Return the four data subsets:
  - `X_train`: features used for training.
  - `X_test`: features used for testing.
  - `y_train`: labels used for training.
  - `y_test`: labels used for testing.

---

## 🌗 How Is the Data Split?

<div align="center">
  <img src="img/img3.png" style="width:600px; height:auto;"/>
</div>

In general, an **80% training / 20% testing** split is a common starting point.

This split provides enough data for the model to learn while keeping a portion of the data aside to evaluate its ability to generalize to new data.

However, this proportion may vary depending on the dataset size and the project's requirements.

### How the Data Is Split Based on the Parameters

The way samples are selected mainly depends on the `shuffle` and `stratify` parameters.

**1. With `shuffle=True` (default value):**

- The samples are randomly shuffled before splitting.
- 80% of the samples are assigned to the training set.
- 20% of the samples are assigned to the testing set.

**2. With `shuffle=False`:**

- The samples retain their original order.
- The first 80% of the samples are assigned to the training set.
- The last 20% of the samples are assigned to the testing set.

**3. With `stratify=y`:**

- The split approximately preserves the proportion of each class in both subsets.
- Samples are distributed to maintain the original class distribution.
- Stratification requires `shuffle=True`.

---

## ⚖️ The **stratify** Parameter

<div align="center">
  <img src="img/img4.png" style="width:600px; height:auto;"/>
</div>

- Preserves the proportion of each class across the training and testing sets.
- Prevents a class from being underrepresented or missing from either subset.
- Its internal workflow can be simplified into six steps:

**1. Determine the number of samples to distribute**

- Identify the total number of samples belonging to each class.

**2. Calculate the theoretical distribution**

- Calculate the ideal number of samples to assign to each class in the training and testing sets, based on their original proportions.

**3. Round down the results**

- Convert the theoretical values into integers by rounding them down.

**4. Identify the largest decimal remainders**

- Compare the decimal parts of the results to identify which classes should receive priority when distributing the remaining samples.

**5. Distribute the remaining samples**

- Add the remaining samples to the classes with the largest decimal remainders to ensure that the expected total number of samples is respected.

**6. Finalize the distribution**

- Build the training and testing sets while preserving the proportions of each class.

---

## 🚩 Prerequisites

### 1. Setting Up the Environment and Installing Dependencies

```bash
# Generate the configuration files
make config

# Create and activate the virtual environment
python3 -m venv myenv
source myenv/bin/activate

# Install dependencies
make requirements
```

### 2. Configuring Environment Variables

⚠️ The project requires the following configuration files:

| File | Purpose |
| --------------- | ----------------------------------------------------------------------------------- |
| `.env` | Contains the environment variables used by the containers. |
| `database.init` | Contains the information required to connect to the database server. |

### 3. Building and Starting the PostgreSQL and pgAdmin Containers

```bash
make up
```

---

## 🚀 Execution

Once the virtual environment is activated and the dependencies are installed, run the program using:

```bash
python3 src/main.py
```

---

## 📚 Documentation

- https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html
- https://stackoverflow.com/questions/13610074/is-there-a-rule-of-thumb-for-how-to-divide-a-dataset-into-training-and-validatio
- https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets#training_validation_and_test_sets
- https://realpython.com/train-test-split-python-data/
- https://datascientist.fr/blog/tutoriel-python-divisez-votre-dataset-avec-train-test-split
- https://fr.moonbooks.org/Articles/Comment-melanger-aleatoirement-les-lignes-dune-dataframe-avec-pandas-/

---

## 🧹 Cleanup

### Deactivating the Virtual Environment

To deactivate the Python virtual environment `myenv`, run:

```bash
deactivate
```

### Removing the Containers and Virtual Environment

To remove the containers and the project's virtual environment, run:

```bash
make clean
```

---

<div align="center">

**Created by Tien LUU**

[⬆ Back to Top](#-table-of-contents)

</div>

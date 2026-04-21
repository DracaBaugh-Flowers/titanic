###

import pandas as pd

data = {
    "PassengerId": [1, 2, 3],
    "Survived": [0, 1, 1],
    "Pclass": [3, 1, 3],
    "Sex": ["male", "female", "female"],
    "Age": [22, 38, 26],
    "Fare": [7.25, 71.2833, 7.925],
    "Embarked": ["S", "C", "S"]
}

df = pd.DataFrame(data)

print(df)
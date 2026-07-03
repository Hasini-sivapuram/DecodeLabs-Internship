
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

print("=" * 60)
print("🌸 AI Flower Classification System")
print("=" * 60)

iris = load_iris()

df = pd.DataFrame(iris.data, columns=iris.feature_names)

df["Species"] = iris.target

print("\nFirst 5 Rows of Dataset:")
print(df.head())

print("\nFeature Names:")
print(iris.feature_names)

print("\nTarget Names:")
print(iris.target_names)

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

model = KNeighborsClassifier(n_neighbors=3)

model.fit(X_train, y_train)

print("\n✅ Model Trained Successfully!")

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy: {:.2f}%".format(accuracy * 100))

print("\nSample Predictions")
print("-" * 60)

for i in range(10):
    actual = iris.target_names[y_test[i]]
    predicted = iris.target_names[predictions[i]]

    print(f"Actual: {actual:12} | Predicted: {predicted}")

print("-" * 60)

print("\nPredict Your Own Flower")

sepal_length = float(input("Sepal Length (cm): "))
sepal_width = float(input("Sepal Width (cm): "))
petal_length = float(input("Petal Length (cm): "))
petal_width = float(input("Petal Width (cm): "))

new_flower = [[
    sepal_length,
    sepal_width,
    petal_length,
    petal_width
]]

prediction = model.predict(new_flower)

flower_name = iris.target_names[prediction[0]]

print("\n🌼 Predicted Flower Species:", flower_name)

print("\nThank you for using the AI Flower Classifier!")
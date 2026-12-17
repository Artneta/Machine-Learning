import numpy as np

# bahasa = ["Python", "JavaScript", "Rust"]
# skor = {"Python": 95, "Rust": 80}
# print(bahasa[2])
# print(skor['Python'])
# dataset = {
#     "model": "gpt-4o",
#     "messages": [
#         {"role": "system", "content": "Kamu adalah asisten belajar."},
#         {"role": "user", "content": "Halo!"},
#     ],
# }
# print(ai_request["messages"][1]["content"])
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# 1. Memuat dataset
iris_dataset = load_iris()

# 2. Membagi data menjadi training set (75%) dan test set (25%)

X_train, X_test, y_train, y_test = train_test_split(
    iris_dataset["data"], iris_dataset["target"], random_state=0
)

print("Bentuk X_train:", X_train.shape)
print("Bentuk X_test:", X_test.shape)

# 3. Membuat Objek Model dengan K=1
knn = KNeighborsClassifier(n_neighbors=1)

# 4. Melatih model dengan training set
knn.fit(X_train, y_train)

# 5. Menguji performa model pada test set
acc_score = knn.score(X_test, y_test)
print(f"Akurasi pada test set: {acc_score:.2f}")

# Urutan fitur: [sepal length, sepal width, petal length, petal width]
data_baru = np.array([[5.0, 2.9, 1.0, 0.2]])
prediksi = knn.predict(data_baru)

print("Kode kelas prediksi:", prediksi)
print("Nama spesies prediksi:", iris_dataset["target_names"][prediksi])

import tensorflow as tf
import matplotlib.pyplot as plt

# Набор данных
mnist = tf.keras.datasets.mnist
(x_train, y_train),(x_test, y_test) = mnist.load_data()

x_train = x_train.reshape(-1, 784).astype('float32') / 255.0
x_test = x_test.reshape(-1, 784).astype('float32') / 255.0


class MyModel(tf.keras.Model):
    def __init__(self, input_shape, target_class):
        super(MyModel, self).__init__()

        self.flat = tf.keras.layers.Flatten()
        self.inputs = tf.keras.layers.InputLayer(input_shape) # Набор слоёв
        self.hidden_1 = tf.keras.layers.Dense(128, activation='relu')
        self.hidden_2 = tf.keras.layers.Dense(64, activation='relu')
        self.outputs = tf.keras.layers.Dense(target_class)

    def call(self, x):
        # x = self.inputs(x)
        x = self.hidden_1(x)
        x = self.hidden_2(x)
        x = self.outputs(x)
        return x



model = MyModel((784,),10)
model.build((None, 784))
model.summary()

# compile() настройк модели
model.compile(
    optimizer=tf.keras.optimizers.Adam(0.001),# Adam — адаптивный оптимизатор
    loss = tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True), # Это функция потерь — «линейка», по которой модель измеряет, насколько она ошиблась.
    metrics=[tf.keras.metrics.SparseCategoricalAccuracy()])

history = model.fit(
    x_train, y_train,
    epochs = 50, # количество обучающих итераций
    batch_size = 32, # размер мини‑партии: сколько примеров (картинок, текстов, строк таблицы) модель обрабатывает за один шаг обновления весов
    steps_per_epoch = 200, # (200 шагов) сколько шагов (батчей) модель сделает за одну эпоху, независимо от того, сколько всего данных у тебя есть
    verbose = 2, # Итоги - показ для пользователя. verbose=0 — тишина., verbose=1 (по умолчанию) — прогресс-бар., verbose=2 — одна строка на эпоху.
    # validation_steps = 50,
    validation_split = 0.2) #  20% данных уйдут в валидацию, 80% — на обучение.

model.evaluate(x_test, y_test) # Оценка модели
y_pred = model.predict(x_test)

print(y_test[0])
print(y_pred[0])

#Построение графика значений потерь и метрик

# График точности
plt.plot(history.history["sparse_categorical_accuracy"])
plt.plot(history.history['val_sparse_categorical_accuracy'])
plt.title('Model accuracy plot') # График точности модели
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend(['Train (обучающие данные)', 'Test (проверочные данные)'], loc='upper left')
plt.show()

# График потерь
plt.plot(history.history['loss'])
plt.plot(history.history['val_loss'])
plt.title('Model loss')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend(['Train (обучающие данные)', 'Test (проверочные данные)'], loc='upper left')
plt.show()




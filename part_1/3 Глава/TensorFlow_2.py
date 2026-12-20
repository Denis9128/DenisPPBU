import tensorflow as tf
import matplotlib.pyplot as plt


mnist = tf.keras.datasets.mnist
(x_train, y_train),(x_test, y_test) = mnist.load_data()

# print(x_train.shape)
# print(y_train.shape)
# print(x_test.shape)
# print(y_test.shape)
# img = tf.keras.utils.array_to_img(x_train[555].reshape(28,28,1)) # Выводит изображение в просмотрщик виндовс
# img.show()

# plt.imshow(x_train[0], cmap='gr
# ay')
# print(f'{y_test[0]}')

'''оздал пустую последовательную модель в Keras - это каркас, куда дальше нужно добавить слои.'''
inputs = tf.keras.Input((784,))
hidden1 = tf.keras.layers.Dense(128, activation='relu')(inputs)
hidden2 = tf.keras.layers.Dense(128, activation='relu')(hidden1)
output = tf.keras.layers.Dense(10)(hidden2)
model = tf.keras.Model(inputs=inputs, outputs=output)
model.summary()

# save_path = r"C:\Users\denis\PycharmProjects\PythonProject_AI\model.png"
tf.keras.utils.plot_model(model, to_file="model2.png",dpi=120, show_shapes =True) #получения визуальной схемы модели в Keras API
# if os.path.exists(save_path):
#     print("Схема создана:", save_path)
# else:
#     print("Файл НЕ создан — смотри ошибки выше в консоли")


plt.show()


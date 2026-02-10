import os
from tensorflow import Keras

(x_test,y_test)=Keras.datasets.mninst.Load_data()
x_train=x_train/255.0
x_test=x_test/255.0
modelo=Keras.models.Sequential()
modelo.add(Keras.layers.Flatten(input_shape=(28,28)), #transforma 28x28 em vetor 784 posiçoes
           Keras.layers.dense(128,activation='relu'), #camada oculta com 128 neutrons
           Keras.layers.dense(10,activation='softmax') # saida: 10 classes (0 a 9)
           modelo.compile(optimizer=)'adam',
           loss='sparse_categorical_crossentropy',
           metrics=['accuracy'])
modelo.fit(x_train,y_train,epochs=5)
teste_loss,teste_acc=modelo.evaluate(x_test,y_test,verbose=2)
print(f"Acuracia do teste: {teste_acc:2f}")
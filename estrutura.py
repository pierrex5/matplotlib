#import matplotlib.pyplot as plt #importando o matplotlib
#dados = [10, 20, 25, 40, 160] #guardando os números
#x = [f"Ricardo{dados[0]}", f"Abner{dados[1]}", f"Julia{dados[2]}", f"Kauã{dados[3]}" ,f"Marcos{dados[4]}"] #os nomes que aparecam no grafico e seus devidos lugares

#plt.bar(x, dados) #Criando o grafico

#plt.show() #Mostrando o grafico


import matplotlib.pyplot as plt

# Usando o estilo 'fivethirtyeight'
plt.style.use('fivethirtyeight')

dados = [10, 20, 25, 40, 160]
x = [f"Ricardo{dados[0]}", f"Abner{dados[1]}", f"Julia{dados[2]}", f"Kauã{dados[3]}" ,f"Marcos{dados[4]}"]

plt.bar(x, dados)
plt.show()
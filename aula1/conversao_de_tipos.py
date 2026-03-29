print(int(2.123123))
print(int("10"))
print(float("10.10"))

#conversão para string
valor = 10
valor_str = str(valor)
print(type(valor))
print(type(valor_str))
print(type(str(10.10)))

# vira um float
print(100 / 2)
# vira um int
print(100 // 2)

# string para numero
preco = "20.50"
idade = "22"
print(float(preco))
print(int(idade))

#erro de conversão
preco = "python"
print(float(preco))

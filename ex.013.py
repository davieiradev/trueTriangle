a = float(input('digam quantos cm tem o segmento de reta:'))
b = float(input('digam quantos cm tem o segmento de reta:'))
c = float(input('digam quantos cm tem o segmento de reta:'))

if b + c > a and a + c > b and a + b > c:
    print('o triangulo pode ser formado')
else:
    print('nao pode ser formado um triangulo')
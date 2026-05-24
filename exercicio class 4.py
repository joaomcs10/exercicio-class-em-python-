"""
Exercício Simulando a Rotina de uma Pessoa

Objetivo:
Neste exercício, você irá implementar uma classe chamada Pessoa que
simula algumas atividades do dia a dia de um indivíduo. A classe deve conter
métodos que representem diferentes ações, como acordar, comer, dirigir e dormir.

Além disso, a classe deve manter o controle dos estados do indivíduo para evitar
ações incompatíveis (por exemplo, não se pode dirigir enquanto come).

Requisitos:

    1. A classe deve ter um construtor que aceite o nome da pessoa como
    parâmetro e inicialize os estados "acordado", "comendo" e "dirigindo" como False.

    2. Implemente métodos para as seguintes ações:
        acordar(): Faz a pessoa acordar, se já não estiver acordada.
        comer(): Permite que a pessoa coma, desde que não esteja dirigindo ou dormindo.
        parar_de_comer(): Faz a pessoa parar de comer, se estiver comendo.
        dirigir(): Permite que a pessoa dirija, desde que não esteja comendo ou dormindo.
        parar_de_dirigir(): Faz a pessoa parar de dirigir, se estiver dirigindo.
        dormir(): Permite que a pessoa durma, desde que não esteja comendo ou dirigindo.

    3. Cada método deve imprimir mensagens adequadas para indicar o que a pessoa
    está fazendo ou por que uma ação não pode ser realizada.

    4. Teste a classe criando um objeto e chamando vários métodos em sequência, simulando
    um dia na vida da pessoa.
"""
class pessoa:
    def __init__(self,nome):
        self.nome = nome
        self.acordado = False
        self.comendo = False
        self.dirigindo = False

    def acordar(self):

        if not self.acordado:

            self.acordado = True

            print(f'{self.nome} esta acordado')

        else:

            print(f'{self.nome} ja esta acordado')

    def comer(self):

        if not self.acordado:
            print(f'{self.nome} não pode comer pois esta dormindo')

        elif self.dirigindo:

            print(f'{self.nome} esta dirigindo e não pode comer')

        elif self.comendo:

            print(f'{self.nome} ja esta comendo')

        else:
            self.comendo = True

            print(f'{self.nome} esta comendo')

    def parar_de_comer(self):

        if self.comendo:

            self.comendo = False

            print(f'{self.nome} parou de comer')

        else:

            print(f'{self.nome} não esta comendo')


    def dirigir(self):

        if not self.acordado:

            print(f'{self.nome} não pode dirigir pois esta dormindo')

        elif self.comendo:

            print(f'{self.nome} não pode dirigir pois esta comendo')

        elif self.dirigindo:

            print(f'{self.nome} ja esta dirigindo')

        else:

            self.dirigindo = True

            print(f'{self.nome} esta dirigindo')

    def parar_de_dirigir(self):

        if self.dirigindo:

            self.dirigindo = False

            print(f'{self.nome} parou de dirigir')

        else:

            print(f'{self.nome} nao estava dirigindo')

    def dormir(self):

        if self.dirigindo:

            print(f'{self.nome} não pode dormir pois esta dirigindo')

        elif self.comendo:

            print(f'{self.nome} nao pode dormir pois esta comendo ')

        else:

            self.acordado = False

            print(f'{self.nome} foi dormir')

nome = str(input('Digite o nome da pessoa: '))
pessoa = pessoa(nome)

while True:

    print('\n--Menu--')
    print('1- para acordar')
    print('2- para comer')
    print('3- parar de comer')
    print('4- para dirigir')
    print('5- parar de dirigir')
    print('6- dormir')
    print('7- sair')

    try:

      entrada = int(input('Digite uma opção : '))

    except ValueError:

       print('entrada invalida')
       continue

    if entrada == 1:

        pessoa.acordar()

    elif entrada == 2:

        pessoa.comer()

    elif entrada == 3:

        pessoa.parar_de_comer()

    elif entrada == 4:

        pessoa.dirigir()

    elif entrada == 5:

        pessoa.parar_de_dirigir()

    elif entrada == 6:

        pessoa.dormir()

    elif entrada == 7:

        print('finalizando...')
        print('programa encerrado')

        break

    else:

        print('Entrada invalida')









from modelos.restaurante import Restaurante
from modelos.cardapio.item_cardapio import ItemCardapio
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida

restaurante_praca = Restaurante('praca','Gourmet')  #Atribuição de valores para variavel
bebida_suco = Bebida('Suco de Melancia',5.0,'Grande')
bebida_suco.aplicar_desconto()
prato_comida = Prato('Coxinha',2.0,'A melhor coxinha da cidade')
prato_comida.aplicar_desconto()
restaurante_praca.adicionar_no_cardapio(bebida_suco)
restaurante_praca.adicionar_no_cardapio(prato_comida)


def main():
    restaurante_praca.exibir_cardapio

if __name__ =='__main__':
    main()
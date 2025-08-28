# ExtraindoDadosComPython
Um script simples que transforma um arquivo CSV em JSON.
![Garota em anime segurando um livro de Python](https://i.pinimg.com/originals/78/fc/68/78fc687dc57910ef4348c7c0003f9785.png)

# Antes de começar
É importante dizer que esse *script* foi feito para a aula de **Programação Web I** (Prof. Rhavy Maia) com o objetivo de fornecer dados reais para os projetos feitos em sala. Nesse projeto, há uma condição para a filtragem dos dados (no meu caso a filtragem se dá pelo `CO_UF` e `NO_UF`). Caso queira utilizar esse *script*, atente-se para esses pequenos detalhes:
  - `read_csv()` - É necessário especificar o arquivo que será lido.
  - `to_json()` é preciso definir o nome de saída para o arquivo.

# Alguns problemas que tive
O arquivo original estava utilizando a codificação de caracteres *ANSI*, e mesmo alterando o parâmetro `enconding` do método `read_csv` para `'mbcs'`, ainda assim os resultados eram salvos de uma maneira indesejada, apesar disso, o argumento `force_ascii` no método `to_json` resolveu esse problema.

# Conclusão
No futuro talvez eu faça algumas modificações, caso queira adicionar novas *features*, sinta-se a vontade.

# Projeto Quer Plantar
O projeto Quer Plantar é um projeto de trabalho de conclusão de curso com o objetivo de viabilizar tecnicamente o funcionamento de Tv-Box em aplicações de inteligência artificial das coisas no âmbito de agricultura de precisão.

O projeto surge da necessidade de novas tecnologias de agricultura inteligente (*Smart Farming*) de baixo custo para o agricultor familiar devido ao crescimento contínuo da demanda de alimentos aliado ao crescimento da população mundial e, em paralelo, o fato de que a maioria de agricultores e fazendeiros no mundo sejam agricultores familiares, enfrentados com desafios de custo, infraestrutura e conhecimento técnico de tecnologias de *Smart Farming* que, se aplicado eficientemente, aumentaria a produtividade do setor agricultor.

O projeto aborda a arquitetura de computação *Edge-Fog-Cloud*, utilizando dispositivos IoT como sensores (DHT11 - umidade e temperatura, FC-28 - umidade do solo, LDR - luminosidade) e o microcontrolador Arduino Mega 2560 na camada *Edge*, responsável pela captura de dados puros. Na camada *Fog*, as Tv-Boxes se encontram, atuando como nós de processamento e anfitriões do modelo de IA *Isolation Forest*, treinado pelo análise dos dados capturados e disparas consequentes de anomalias. O pipeline de dados e processamento da arquitetura é mostrado abaixo:

![pipeline](<fluxo de pipeline2.jpg>)
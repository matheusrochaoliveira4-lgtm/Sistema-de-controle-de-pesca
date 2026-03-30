# Sistema de Controle de Pesca

Um script desenvolvido para automatizar a verificação de limites de peso na pesca e aplicar as devidas penalidades (multas) ou bonificações aos pescadores, conforme a regulamentação local.

## 📋 Regras de Negócio
- **Limite de peso permitido:** 50.0 kg.
- **Multa:** R$ 4,00 para cada excedente (ou taxa fixa).
- **Bonificação:** R$ 1,00 de bônus para pescadores dentro do limite.

## 🚀 Como Executar
1. Certifique-se de ter o Python instalado.
2. Execute o arquivo: `python controle_pesca.py`
3. Insira o peso do peixe (em kg) quando solicitado.

## 🛠️ Tecnologias
- Python 3.x

## 📈 Melhorias Aplicadas
- **Constantes:** Definição de limites e taxas como constantes no topo, facilitando ajustes futuros.
- **Formatação de Saída:** Uso de f-strings para garantir que o resultado seja apresentado como valor monetário (R$).
- **Tratamento de Exceção:** Proteção contra entradas de dados inválidas (ex: texto em vez de números).

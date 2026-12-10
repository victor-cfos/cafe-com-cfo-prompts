
from decimal import Decimal as D
E=[("E1","03/11","Crédito PIX - Cliente Alfa","12500.00"),("E2","05/11","Débito boleto - Fornecedor Beta","-8200.00"),("E3","07/11","Tarifa pacote de serviços","-189.90"),("E4","10/11","Crédito TED - Cliente Gama","23400.00"),("E5","12/11","Débito folha de pagamento","-31750.00"),("E6","14/11","Débito boleto - Fornecedor Delta","-4380.00"),("E7","14/11","Débito boleto - Fornecedor Delta","-4380.00"),("E8","18/11","Crédito PIX - Cliente Épsilon","9870.00"),("E9","20/11","IOF","-37.12"),("E10","25/11","Rendimento aplicação automática","412.35"),("E11","28/11","Débito DARF","-6915.40"),("E12","29/11","Crédito PIX - sem identificação","1500.00")]
L=[("L1","03/11","Recebimento Cliente Alfa - NF 1021","12500.00"),("L2","05/11","Pagamento Fornecedor Beta - NF 7781","-8200.00"),("L3","05/11","Pagamento Fornecedor Beta - NF 7781","-8200.00"),("L4","10/11","Recebimento Cliente Gama - NF 1033","23400.00"),("L5","12/11","Folha de pagamento novembro","-31750.00"),("L6","14/11","Pagamento Fornecedor Delta - NF 552","-4380.00"),("L7","18/11","Recebimento Cliente Épsilon - NF 1040","9780.00"),("L8","28/11","DARF IRPJ/CSLL","-6915.40"),("L9","30/11","Pagamento Fornecedor Zeta - cheque 000123","-2640.00"),("L10","30/11","Depósito Cliente Ômega - NF 1047","5000.00")]
si=D("85000.00")
sb=si+sum(D(x[3]) for x in E); sl=si+sum(D(x[3]) for x in L)
print("saldo final extrato",sb,"saldo final razao",sl,"dif",sb-sl)
# reconciliation: adjusted ledger = sl + bank-only items + fix duplicates/differences ; adjusted bank = sb + deposit in transit - outstanding cheque
adj_bank = sb + D("5000.00") - D("2640.00")
adj_led = sl + D("8200.00") + D("90.00") - D("189.90") - D("37.12") + D("412.35") + D("1500.00") - D("4380.00")
print("banco ajustado",adj_bank,"razao ajustado",adj_led,"dif",adj_bank-adj_led)
open("/tmp/sb.txt","w").write(f"{sb}|{sl}")

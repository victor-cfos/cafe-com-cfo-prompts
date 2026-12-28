# Gabarito do prompt #14 (dados fictícios)
folha=400000; meses=6.5; enc=0.358
ferias=folha*meses/12*4/3*(1+enc)
est={"ferias":ferias,"13o":0.0,"pecld":900000+0.5*300000,"conting":350000.0,"plr":400000.0}
saldo={"ferias":610000.0,"13o":48000.0,"pecld":820000.0,"conting":350000.0,"plr":300000.0}
for k in est:
    d=saldo[k]-est[k]
    print(f"{k:8s} saldo={saldo[k]:>13,.2f} est={est[k]:>13,.2f} dif={d:>+13,.2f} {'Investigar' if abs(d)>10000 else 'OK'}")
ts=sum(saldo.values()); te=sum(est.values())
print(f"TOTAL    saldo={ts:>13,.2f} est={te:>13,.2f} dif={ts-te:>+13,.2f}")
rev=sum(saldo[k]-est[k] for k in est if saldo[k]-est[k]>10000)
comp=sum(saldo[k]-est[k] for k in est if saldo[k]-est[k]<-10000)
print(f"reversoes={rev:,.2f} complementos={comp:,.2f} efeito_liquido={rev+comp:,.2f}")

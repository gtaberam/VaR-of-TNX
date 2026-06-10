import QuantLib as ql
import pandas as pd
from datetime import datetime
import numpy as np
import matplotlib.pyplot as plt
import os 

#We define the nominal value
N = 100
a = 0.95

#Take from the data, the days when we are going to evaluate the bond
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "datos.csv")

data = pd.read_csv(file_path, sep=";", index_col=0)

#Sacamos los precios del bono en 10 años y las fechas en las que se valora el bono
#We take the bond values and the dates 
yr10 = list(data["10 yr"])[-512:] 
dates = list(data.index) 

def str_to_ql(s):
    d = datetime.strptime(s, "%m/%d/%Y")
    return ql.Date(d.day, d.month, d.year)
dates = list(data.index)
qldates = [str_to_ql(d) for d in dates]

#We calculate the shocks
shocks = [(yr10[j+10]-yr10[j])/100 for j in range(len(yr10)-10)]  

r0 = yr10[-1]/100

#We define the zero coupon bond at the dates when we have info
bond = ql.ZeroCouponBond(0,ql.TARGET(),N,qldates[-1] + ql.Period(1,ql.Years))

#We define the yield curve
yield_curve = ql.FlatForward(0, ql.TARGET(), r0 , ql.Actual360())

#We are going to evaluate the bond at the last day, so we define the evaluationDate
ql.Settings.instance().evaluationDate = qldates[-1]

#Now we made the handle to the yield curve and we create the engine to do the discount of the bond value
handle = ql.YieldTermStructureHandle(yield_curve)
engine = ql.DiscountingBondEngine(handle)
bond.setPricingEngine(engine)

B0 = bond.NPV()

#Ahora, con los shocks que hemos calculado calculamos los r_i = r_0 + s_i
#Now we calculate the rates, r_i = r0+s_i
rates = [r0+s for s in shocks]
B = []
for r in rates: 
    yield_curve = ql.FlatForward(0, ql.TARGET(), r , ql.Actual360())
    handle = ql.YieldTermStructureHandle(yield_curve)
    engine = ql.DiscountingBondEngine(handle)
    bond.setPricingEngine(engine)
    B.append(bond.NPV())

#Calculate PnL
PnL = [bi-B0 for bi in B]

print("VaR(",a,") = ",np.quantile(np.array(PnL),1-a))

var = np.quantile(np.array(PnL),1-a)

#EXTRA: We do a plot to show the distribution
plt.hist(PnL, bins=20, edgecolor='black', color='steelblue', linewidth=0.5)
plt.axvline(var, color='red', linestyle='--', label=f'VaR {int(a*100)}%: {var:.4f}')
plt.xlabel("PnL")
plt.ylabel("Frecuencia")
plt.title("Distribución del PnL")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()
plt.show()

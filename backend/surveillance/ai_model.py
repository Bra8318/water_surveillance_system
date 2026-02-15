import pandas as pd
def predict_outbreak():
    from .models import WaterReport
    qs = WaterReport.objects.all()
    if not qs.exists():
        return {"Prediction": "No Water Data Present!"}
    df = pd.DataFrame(list(qs.values('ph','turbidity')))
    risk = ((df['ph']<6) | (df['ph']>8)).mean()
    
    if risk > 0.5:
        return {"Prediction" : "High Risk","risk_score":round(risk,2)}
    else:
        return {"Prediction" : "Low Risk"}
   
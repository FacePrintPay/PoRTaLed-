from fastapi import FastAPI
app=FastAPI(title='PoRTaLed-')
@app.get('/api/health')
def h(): return {'status':'ok','node':'PoRTaLed-'}

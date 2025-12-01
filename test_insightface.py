from insightface.app import FaceAnalysis

app = FaceAnalysis(name='buffalo_l')
app.prepare(ctx_id=0)  # 如果你用 CPU，把 ctx_id 设置为 -1：  app.prepare(ctx_id=-1)
print("model loaded")

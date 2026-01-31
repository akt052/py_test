from enum import Enum
from fastapi import FastAPI

class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"

app = FastAPI()

@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name.value is "alexnet":
        return {"model_name": model_name, "message": f"deep learning {model_name}"}
    elif model_name.value is "resnet":
        return {"model_name": model_name, "message": f"deep learning CNN {model_name}"}
    else:
        return {"model_name": model_name, "message": f"deep learning {model_name}"}

# from fastapi import FastAPI

# app = FastAPI()


# @app.get("/files/{file_path:path}")
# async def read_file(file_path: str):
#     return {"file_path": file_path}
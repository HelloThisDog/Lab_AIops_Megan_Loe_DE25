from fastapi import FastAPI
from backend.data_models import Prompt
from backend.agents import image_chef

app = FastAPI()

@app.post("/image_chef/query")
async def recipe_fridge(query: Prompt):
    result = await image_chef.run(query.prompt)

    return result.output
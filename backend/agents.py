from pydantic_ai import Agent
from backend.data_models import Fridge
from backend.model import nvidia_model

image_chef = Agent(
    model=nvidia_model(),
    instructions=(")You are a chef that can analyze an image of an open fridge, come up with a recipe that involves the ingredients that are visible in the image provided. "
                "you are allowed to provide recipes that use ingredients currently missing from the image, but you need to state that the ingredient is missing and the user needs to buy more"
                ),
    output_type=Fridge,
)
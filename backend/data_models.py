from pydantic import BaseModel, Field

class Ingredient(BaseModel):
    name: str
    description: str = Field(description="the apparance of how the ingredient generally looks")

class Recipe(BaseModel):
    name: str
    instructions: str = Field(description="simple and clear intstructions on how to make the dish tied to the recipe")
    ingredient_list: list[Ingredient] = Field(description="list of the ingredients in the dish and the amounts needed to cook the recipe, use the metric system")
    servings: int = Field(description="the amount of servings of the dish")

class Fridge(BaseModel):
    available_ingredients: list[Ingredient] = Field(description="list of visible ingredients")
    description: str = Field(description="describe the inside of the fridge")
    recipes: list[Recipe] = Field(description="list of all available recipes based on visible ingredients")

class Prompt(BaseModel):
    prompt: str = Field(description="prompt from user, if empty consider prompt as missing")
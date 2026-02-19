import outlines
import openai
import os

# Create the client
client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
from pydantic import BaseModel
from pydantic import BaseModel, Field, model_validator
import math

# A type alias for a 3D vector to keep the model clean
class Vector3D(BaseModel):
    x: float = Field(...,description="X component of vector")
    y: float = Field(...,description="Y component of vector")
    z: float = Field(...,description="Z component of vector")

class LatticeVectors(BaseModel):
    """
    Represents the three fundamental translation vectors defining a crystal unit cell.
    Vectors are typically represented in Cartesian coordinates (usually in Ångströms).
    """
    a: Vector3D = Field(..., description="First lattice vector (x, y, z)")
    b: Vector3D = Field(..., description="Second lattice vector (x, y, z)")
    c: Vector3D = Field(..., description="Third lattice vector (x, y, z)")

model = outlines.from_openai(
    client,
    "anthropic/claude-sonnet-4.5"
)
structure = model(
    "Give me the bcc structure of Silicon",
    LatticeVectors
)
structure = LatticeVectors.model_validate_json(structure)
print(structure)
print(type(structure))
print("Cubic structure = ",model("Give me the cubic structure of Silicon",LatticeVectors))

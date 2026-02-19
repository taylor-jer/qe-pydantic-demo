import outlines
import openai
import os

# Create your favorite LLM client. I use openRouter but if u have an OPENAI_API_KEY that will work too.
client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
# the outlines client from dottxt-ai is what **GUARANTEES** the structure you get back will have
# the correct types based on the pydantic class. no need to write LLM code to "parse" stuff
model = outlines.from_openai(
    client,
    "z-ai/glm-5"
    #"google/gemini-3-pro-preview" #anthropic/claude-sonnet-4.5" # you can give this openai/gpt4o as well
)


# this first version uses knowledge that the LLM may have stored in its weights, a better
# version uses the prompt with a MaterialsProject MCP server to retrieve data from the MP project.
def structure_directly_from_prompt(prompt):
    # this class looks like the right class to describe cell vectors
    from pydantic_espresso.card.pw.cell_parameters import CellParametersCard
    structure = model(
        prompt,
        CellParametersCard
    )
    return CellParametersCard.model_validate_json(structure)
cubic = structure_directly_from_prompt("Give me the cubic structure of Silicon")
print('# Cubic ')
print('# This is an instance of CellParametersCard')
print(type(cubic))
print('-----------------------')
print('QE output format provided by pydantic-espresso: ')
print(cubic)
print('JSON format (AI readable): ',cubic.model_dump_json())
print('Python literal ',cubic.model_dump())
print('# Primitive ')
diamond = structure_directly_from_prompt("Give me the primitive unit cell of Silicon")
print('QE output format provided by pydantic-espresso: ')
print(diamond)
print('JSON format (AI readable): ',diamond.model_dump_json())
print('Python literal ',diamond.model_dump())
# enforce units
print(structure_directly_from_prompt("Give me the primitive unit cell of Silicon in atomic units"))
print(structure_directly_from_prompt("Give me the primitive unit cell of Silicon in angstrom"))

# another improvement here is to give the LLM tools so it can decide whether you want cell vectors or atomic positions, or 
# whatever. right now, a "human" needs to spefically call "structure_from_prompt", but with a list of tools, then the LLM could
# interpret what a human would say and guess what it meant and fetch it

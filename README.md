# qe-pydantic-demo

Install uv:
```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

To run (assumes you have an OpenRouter API key, alternatively can be setup with OpenAI API key easily).
Note that it takes a while to install the packages because pydantic-espresso uses QuantumEspresso as a submodule
and that repo takes a very long time to clone. 

```
uv run demo.py 
```

Output:

```
 Cubic 
# This is an instance of CellParametersCard
<class 'pydantic_espresso.card.pw.cell_parameters.CellParametersCard'>
-----------------------
QE output format provided by pydantic-espresso: 
CELL_PARAMETERS (angstrom)
  5.43 0.0 0.0
  0.0 5.43 0.0
  0.0 0.0 5.43
JSON format (AI readable):  {"units":"angstrom","vectors":[[5.43,0.0,0.0],[0.0,5.43,0.0],[0.0,0.0,5.43]]}
Python literal  {'units': 'angstrom', 'vectors': ((5.43, 0.0, 0.0), (0.0, 5.43, 0.0), (0.0, 0.0, 5.43))}
# Primitive 
QE output format provided by pydantic-espresso: 
CELL_PARAMETERS (angstrom)
  3.867 0.0 0.0
  1.9335000000000002 3.3485143741685413 0.0
  1.9335000000000002 1.1161714580561806 3.157094664831883
JSON format (AI readable):  {"units":"angstrom","vectors":[[3.867,0.0,0.0],[1.9335000000000002,3.3485143741685413,0.0],[1.9335000000000002,1.1161714580561806,3.157094664831883]]}
Python literal  {'units': 'angstrom', 'vectors': ((3.867, 0.0, 0.0), (1.9335000000000002, 3.3485143741685413, 0.0), (1.9335000000000002, 1.1161714580561806, 3.157094664831883))}
CELL_PARAMETERS (bohr)
  0.0 5.13 5.13
  5.13 0.0 5.13
  5.13 5.13 0.0
CELL_PARAMETERS (angstrom)
  3.84 0.0 0.0
  1.92 3.33 0.0
  1.92 1.11 3.14
```

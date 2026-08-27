from pydantic import BaseModel

class DealRecord(BaseModel):
    client_name : str      #(Must be text)
    contract_value : int   #(Must be a whole number)
    is_active : bool       #(Must be a boolean: True/False)
    department : str       #(Must be text)
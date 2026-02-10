from pydantic import BaseModel,Field, model_validator
#sprawdzanie typów danych wejściowych pliku JSON, przy złych typach błąd 422
#liczba ujemna da błąd 422
class PriceInput(BaseModel):
    Close: float = Field(..., ge=0)
    High: float = Field(..., ge=0)
    Low: float = Field(..., ge=0)
    Open: float = Field(..., ge=0)
    Volume: float = Field(..., ge=0)

# walidacja logiki ceny srebra, High, Low, Close, Open
    @model_validator(mode="after")
    def check_price_logic(self):
        if not (self.High >= self.Low):
            raise ValueError("High must be greater than or equal to Low")

        if not (self.High >= self.Close >= self.Low):
            raise ValueError("Close must be between Low and High")

        if not (self.High >= self.Open >= self.Low):
            raise ValueError("Open must be between Low and High")

        return self


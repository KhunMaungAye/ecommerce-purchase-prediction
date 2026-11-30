from typing import Literal

from pydantic import BaseModel, Field


class Session(BaseModel):
    Administrative: int = Field(ge=0)
    Informational: int = Field(ge=0)
    ProductRelated: int = Field(ge=0)

    Administrative_Duration: float = Field(ge=0)
    Informational_Duration: float = Field(ge=0)
    ProductRelated_Duration: float = Field(ge=0)
    BounceRates: float = Field(ge=0, le=1)
    ExitRates: float = Field(ge=0, le=1)
    PageValues: float = Field(ge=0)
    SpecialDay: float = Field(ge=0, le=1)

    Month: Literal[
        "Jan", "Feb", "Mar", "Apr", "May", "June", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]
    OperatingSystems: int
    Browser: int
    Region: int
    TrafficType: int
    VisitorType: Literal["New_Visitor", "Returning_Visitor", "Other"]
    Weekend: bool

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "Administrative": 2,
                    "Administrative_Duration": 80.0,
                    "Informational": 0,
                    "Informational_Duration": 0.0,
                    "ProductRelated": 35,
                    "ProductRelated_Duration": 1200.5,
                    "BounceRates": 0.0,
                    "ExitRates": 0.015,
                    "PageValues": 25.0,
                    "SpecialDay": 0.0,
                    "Month": "Nov",
                    "OperatingSystems": 2,
                    "Browser": 2,
                    "Region": 1,
                    "TrafficType": 2,
                    "VisitorType": "New_Visitor",
                    "Weekend": False,
                }
            ]
        }
    }


class Prediction(BaseModel):
    will_purchase: bool
    probability: float

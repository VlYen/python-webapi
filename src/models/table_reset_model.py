from pydantic import AliasChoices, BaseModel, Field
from typing import Optional

class TableResetModel(BaseModel):
    TableName: str = Field(
        ...,
        max_length=50,
        validation_alias=AliasChoices("tableName", "TableName"),
        serialization_alias="tableName",
    )
    # Key: Optional[str] = Field(
    #     ...,
    #     max_length=150,
    #     validation_alias=AliasChoices("Key", "key"),
    #     serialization_alias="key",
    # )


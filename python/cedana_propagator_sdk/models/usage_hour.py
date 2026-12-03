from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .usage_push_row import UsagePushRow

@dataclass
class UsageHour(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Start of a UTC hour.
    hour: Optional[datetime.datetime] = None
    # The rows property
    rows: Optional[list[UsagePushRow]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UsageHour:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UsageHour
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UsageHour()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .usage_push_row import UsagePushRow

        from .usage_push_row import UsagePushRow

        fields: dict[str, Callable[[Any], None]] = {
            "hour": lambda n : setattr(self, 'hour', n.get_datetime_value()),
            "rows": lambda n : setattr(self, 'rows', n.get_collection_of_object_values(UsagePushRow)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_datetime_value("hour", self.hour)
        writer.write_collection_of_object_values("rows", self.rows)
        writer.write_additional_data_value(self.additional_data)
    


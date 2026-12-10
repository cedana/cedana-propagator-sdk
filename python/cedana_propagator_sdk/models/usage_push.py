from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .usage_hour import UsageHour

@dataclass
class UsagePush(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The clusterID property
    cluster_i_d: Optional[UUID] = None
    # The hours property
    hours: Optional[list[UsageHour]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UsagePush:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UsagePush
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UsagePush()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .usage_hour import UsageHour

        from .usage_hour import UsageHour

        fields: dict[str, Callable[[Any], None]] = {
            "clusterID": lambda n : setattr(self, 'cluster_i_d', n.get_uuid_value()),
            "hours": lambda n : setattr(self, 'hours', n.get_collection_of_object_values(UsageHour)),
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
        writer.write_uuid_value("clusterID", self.cluster_i_d)
        writer.write_collection_of_object_values("hours", self.hours)
        writer.write_additional_data_value(self.additional_data)
    


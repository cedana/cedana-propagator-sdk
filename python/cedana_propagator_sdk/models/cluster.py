from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .token_factory_status import TokenFactoryStatus

@dataclass
class Cluster(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The id property
    id: Optional[UUID] = None
    # The kind property
    kind: Optional[str] = None
    # The last_sync property
    last_sync: Optional[datetime.datetime] = None
    # The name property
    name: Optional[str] = None
    # The status property
    status: Optional[str] = None
    # The token_factory property
    token_factory: Optional[TokenFactoryStatus] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Cluster:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Cluster
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Cluster()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .token_factory_status import TokenFactoryStatus

        from .token_factory_status import TokenFactoryStatus

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "kind": lambda n : setattr(self, 'kind', n.get_str_value()),
            "last_sync": lambda n : setattr(self, 'last_sync', n.get_datetime_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_str_value()),
            "token_factory": lambda n : setattr(self, 'token_factory', n.get_object_value(TokenFactoryStatus)),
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
        writer.write_uuid_value("id", self.id)
        writer.write_str_value("kind", self.kind)
        writer.write_datetime_value("last_sync", self.last_sync)
        writer.write_str_value("name", self.name)
        writer.write_str_value("status", self.status)
        writer.write_object_value("token_factory", self.token_factory)
        writer.write_additional_data_value(self.additional_data)
    


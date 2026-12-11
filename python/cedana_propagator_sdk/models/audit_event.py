from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class AuditEvent(AdditionalDataHolder, Parsable):
    """
    An audit event (CloudEvents 1.0); its id identifies it within the cluster.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Who made the change, as the cluster authenticated them; empty for the spoke's own.
    actor: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The subject property
    subject: Optional[str] = None
    # The time property
    time: Optional[datetime.datetime] = None
    # The type property
    type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AuditEvent:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AuditEvent
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AuditEvent()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "actor": lambda n : setattr(self, 'actor', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "subject": lambda n : setattr(self, 'subject', n.get_str_value()),
            "time": lambda n : setattr(self, 'time', n.get_datetime_value()),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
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
        writer.write_str_value("actor", self.actor)
        writer.write_str_value("id", self.id)
        writer.write_str_value("subject", self.subject)
        writer.write_datetime_value("time", self.time)
        writer.write_str_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    


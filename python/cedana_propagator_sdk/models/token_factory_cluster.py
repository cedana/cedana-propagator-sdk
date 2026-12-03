from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .summary import Summary

@dataclass
class TokenFactoryCluster(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The clusterID property
    cluster_i_d: Optional[UUID] = None
    # The clusterName property
    cluster_name: Optional[str] = None
    # The generatedAt property
    generated_at: Optional[datetime.datetime] = None
    # When the latest snapshot arrived.
    last_seen: Optional[datetime.datetime] = None
    # The spokeVersion property
    spoke_version: Optional[str] = None
    # The cluster-list summary, read off a snapshot when it is stored.
    summary: Optional[Summary] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TokenFactoryCluster:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TokenFactoryCluster
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TokenFactoryCluster()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .summary import Summary

        from .summary import Summary

        fields: dict[str, Callable[[Any], None]] = {
            "clusterID": lambda n : setattr(self, 'cluster_i_d', n.get_uuid_value()),
            "clusterName": lambda n : setattr(self, 'cluster_name', n.get_str_value()),
            "generatedAt": lambda n : setattr(self, 'generated_at', n.get_datetime_value()),
            "lastSeen": lambda n : setattr(self, 'last_seen', n.get_datetime_value()),
            "spokeVersion": lambda n : setattr(self, 'spoke_version', n.get_str_value()),
            "summary": lambda n : setattr(self, 'summary', n.get_object_value(Summary)),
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
        writer.write_str_value("clusterName", self.cluster_name)
        writer.write_datetime_value("generatedAt", self.generated_at)
        writer.write_datetime_value("lastSeen", self.last_seen)
        writer.write_str_value("spokeVersion", self.spoke_version)
        writer.write_object_value("summary", self.summary)
        writer.write_additional_data_value(self.additional_data)
    


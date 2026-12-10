from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class UsageRow(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The budgetCenter property
    budget_center: Optional[str] = None
    # The clusterID property
    cluster_i_d: Optional[UUID] = None
    # The gpuHours property
    gpu_hours: Optional[float] = None
    # The gpuUSD property
    gpu_u_s_d: Optional[float] = None
    # The hour property
    hour: Optional[datetime.datetime] = None
    # The providerUSD property
    provider_u_s_d: Optional[float] = None
    # The requests property
    requests: Optional[int] = None
    # The team property
    team: Optional[str] = None
    # The tokens property
    tokens: Optional[int] = None
    # The workload property
    workload: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UsageRow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UsageRow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UsageRow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "budgetCenter": lambda n : setattr(self, 'budget_center', n.get_str_value()),
            "clusterID": lambda n : setattr(self, 'cluster_i_d', n.get_uuid_value()),
            "gpuHours": lambda n : setattr(self, 'gpu_hours', n.get_float_value()),
            "gpuUSD": lambda n : setattr(self, 'gpu_u_s_d', n.get_float_value()),
            "hour": lambda n : setattr(self, 'hour', n.get_datetime_value()),
            "providerUSD": lambda n : setattr(self, 'provider_u_s_d', n.get_float_value()),
            "requests": lambda n : setattr(self, 'requests', n.get_int_value()),
            "team": lambda n : setattr(self, 'team', n.get_str_value()),
            "tokens": lambda n : setattr(self, 'tokens', n.get_int_value()),
            "workload": lambda n : setattr(self, 'workload', n.get_str_value()),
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
        writer.write_str_value("budgetCenter", self.budget_center)
        writer.write_uuid_value("clusterID", self.cluster_i_d)
        writer.write_float_value("gpuHours", self.gpu_hours)
        writer.write_float_value("gpuUSD", self.gpu_u_s_d)
        writer.write_datetime_value("hour", self.hour)
        writer.write_float_value("providerUSD", self.provider_u_s_d)
        writer.write_int_value("requests", self.requests)
        writer.write_str_value("team", self.team)
        writer.write_int_value("tokens", self.tokens)
        writer.write_str_value("workload", self.workload)
        writer.write_additional_data_value(self.additional_data)
    


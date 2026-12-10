from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class Summary(AdditionalDataHolder, Parsable):
    """
    The cluster-list summary, read off a snapshot when it is stored.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The gpusHeld property
    gpus_held: Optional[int] = None
    # The gpusTotal property
    gpus_total: Optional[int] = None
    # Models with at least one ready replica.
    models_running: Optional[int] = None
    # Sum of `policies[].providerSpend`, which the spoke reports for today.
    provider_spend_today: Optional[float] = None
    # Sum of `flow[].requests`, which the spoke reports over the last hour.
    requests_last_hour: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Summary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Summary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Summary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "gpusHeld": lambda n : setattr(self, 'gpus_held', n.get_int_value()),
            "gpusTotal": lambda n : setattr(self, 'gpus_total', n.get_int_value()),
            "modelsRunning": lambda n : setattr(self, 'models_running', n.get_int_value()),
            "providerSpendToday": lambda n : setattr(self, 'provider_spend_today', n.get_float_value()),
            "requestsLastHour": lambda n : setattr(self, 'requests_last_hour', n.get_float_value()),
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
        writer.write_int_value("gpusHeld", self.gpus_held)
        writer.write_int_value("gpusTotal", self.gpus_total)
        writer.write_int_value("modelsRunning", self.models_running)
        writer.write_float_value("providerSpendToday", self.provider_spend_today)
        writer.write_float_value("requestsLastHour", self.requests_last_hour)
        writer.write_additional_data_value(self.additional_data)
    


from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .priority import Priority
    from .schedule_window import ScheduleWindow

@dataclass
class Policy(AdditionalDataHolder, Parsable):
    """
    A policy at one scope; an absent field inherits from the next scope.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Seconds without a request before the model parks to its floor.
    idle_seconds: Optional[int] = None
    # Team policies only: GPUs the team's models may hold.
    max_gpus: Optional[int] = None
    # The max_replicas property
    max_replicas: Optional[int] = None
    # Team policies only: models of the team with replicas at once.
    max_resident_models: Optional[int] = None
    # The min_replicas property
    min_replicas: Optional[int] = None
    # Keeps at least one replica warm.
    never_park: Optional[bool] = None
    # The priority property
    priority: Optional[Priority] = None
    # Seconds the gateway holds a request for a model that is not ready, then answers 503.
    queue_timeout_seconds: Optional[int] = None
    # The schedules property
    schedules: Optional[list[ScheduleWindow]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Policy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Policy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Policy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .priority import Priority
        from .schedule_window import ScheduleWindow

        from .priority import Priority
        from .schedule_window import ScheduleWindow

        fields: dict[str, Callable[[Any], None]] = {
            "idle_seconds": lambda n : setattr(self, 'idle_seconds', n.get_int_value()),
            "max_gpus": lambda n : setattr(self, 'max_gpus', n.get_int_value()),
            "max_replicas": lambda n : setattr(self, 'max_replicas', n.get_int_value()),
            "max_resident_models": lambda n : setattr(self, 'max_resident_models', n.get_int_value()),
            "min_replicas": lambda n : setattr(self, 'min_replicas', n.get_int_value()),
            "never_park": lambda n : setattr(self, 'never_park', n.get_bool_value()),
            "priority": lambda n : setattr(self, 'priority', n.get_enum_value(Priority)),
            "queue_timeout_seconds": lambda n : setattr(self, 'queue_timeout_seconds', n.get_int_value()),
            "schedules": lambda n : setattr(self, 'schedules', n.get_collection_of_object_values(ScheduleWindow)),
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
        writer.write_int_value("idle_seconds", self.idle_seconds)
        writer.write_int_value("max_gpus", self.max_gpus)
        writer.write_int_value("max_replicas", self.max_replicas)
        writer.write_int_value("max_resident_models", self.max_resident_models)
        writer.write_int_value("min_replicas", self.min_replicas)
        writer.write_bool_value("never_park", self.never_park)
        writer.write_enum_value("priority", self.priority)
        writer.write_int_value("queue_timeout_seconds", self.queue_timeout_seconds)
        writer.write_collection_of_object_values("schedules", self.schedules)
        writer.write_additional_data_value(self.additional_data)
    


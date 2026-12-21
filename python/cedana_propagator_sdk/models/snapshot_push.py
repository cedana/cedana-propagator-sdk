from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .audit_event import AuditEvent
    from .decision import Decision
    from .snapshot_push_checkpoints import SnapshotPush_checkpoints
    from .snapshot_push_flow import SnapshotPush_flow
    from .snapshot_push_gpus import SnapshotPush_gpus
    from .snapshot_push_models import SnapshotPush_models
    from .snapshot_push_nodes import SnapshotPush_nodes
    from .snapshot_push_policies import SnapshotPush_policies
    from .snapshot_push_rollouts import SnapshotPush_rollouts
    from .snapshot_push_workloads import SnapshotPush_workloads

@dataclass
class SnapshotPush(AdditionalDataHolder, Parsable):
    """
    What a spoke pushes every minute. Array elements are opaque apart from the fieldsthe summary and the decision log read; unknown fields are kept in the stored body.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The checkpoints property
    checkpoints: Optional[list[SnapshotPush_checkpoints]] = None
    # The clusterID property
    cluster_i_d: Optional[UUID] = None
    # The decisions property
    decisions: Optional[list[Decision]] = None
    # The events property
    events: Optional[list[AuditEvent]] = None
    # The flow property
    flow: Optional[list[SnapshotPush_flow]] = None
    # The generatedAt property
    generated_at: Optional[datetime.datetime] = None
    # The gpus property
    gpus: Optional[list[SnapshotPush_gpus]] = None
    # The models property
    models: Optional[list[SnapshotPush_models]] = None
    # The nodes property
    nodes: Optional[list[SnapshotPush_nodes]] = None
    # The policies property
    policies: Optional[list[SnapshotPush_policies]] = None
    # The rollouts property
    rollouts: Optional[list[SnapshotPush_rollouts]] = None
    # The spokeVersion property
    spoke_version: Optional[str] = None
    # The workloads property
    workloads: Optional[list[SnapshotPush_workloads]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SnapshotPush:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SnapshotPush
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SnapshotPush()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .audit_event import AuditEvent
        from .decision import Decision
        from .snapshot_push_checkpoints import SnapshotPush_checkpoints
        from .snapshot_push_flow import SnapshotPush_flow
        from .snapshot_push_gpus import SnapshotPush_gpus
        from .snapshot_push_models import SnapshotPush_models
        from .snapshot_push_nodes import SnapshotPush_nodes
        from .snapshot_push_policies import SnapshotPush_policies
        from .snapshot_push_rollouts import SnapshotPush_rollouts
        from .snapshot_push_workloads import SnapshotPush_workloads

        from .audit_event import AuditEvent
        from .decision import Decision
        from .snapshot_push_checkpoints import SnapshotPush_checkpoints
        from .snapshot_push_flow import SnapshotPush_flow
        from .snapshot_push_gpus import SnapshotPush_gpus
        from .snapshot_push_models import SnapshotPush_models
        from .snapshot_push_nodes import SnapshotPush_nodes
        from .snapshot_push_policies import SnapshotPush_policies
        from .snapshot_push_rollouts import SnapshotPush_rollouts
        from .snapshot_push_workloads import SnapshotPush_workloads

        fields: dict[str, Callable[[Any], None]] = {
            "checkpoints": lambda n : setattr(self, 'checkpoints', n.get_collection_of_object_values(SnapshotPush_checkpoints)),
            "clusterID": lambda n : setattr(self, 'cluster_i_d', n.get_uuid_value()),
            "decisions": lambda n : setattr(self, 'decisions', n.get_collection_of_object_values(Decision)),
            "events": lambda n : setattr(self, 'events', n.get_collection_of_object_values(AuditEvent)),
            "flow": lambda n : setattr(self, 'flow', n.get_collection_of_object_values(SnapshotPush_flow)),
            "generatedAt": lambda n : setattr(self, 'generated_at', n.get_datetime_value()),
            "gpus": lambda n : setattr(self, 'gpus', n.get_collection_of_object_values(SnapshotPush_gpus)),
            "models": lambda n : setattr(self, 'models', n.get_collection_of_object_values(SnapshotPush_models)),
            "nodes": lambda n : setattr(self, 'nodes', n.get_collection_of_object_values(SnapshotPush_nodes)),
            "policies": lambda n : setattr(self, 'policies', n.get_collection_of_object_values(SnapshotPush_policies)),
            "rollouts": lambda n : setattr(self, 'rollouts', n.get_collection_of_object_values(SnapshotPush_rollouts)),
            "spokeVersion": lambda n : setattr(self, 'spoke_version', n.get_str_value()),
            "workloads": lambda n : setattr(self, 'workloads', n.get_collection_of_object_values(SnapshotPush_workloads)),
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
        writer.write_collection_of_object_values("checkpoints", self.checkpoints)
        writer.write_uuid_value("clusterID", self.cluster_i_d)
        writer.write_collection_of_object_values("decisions", self.decisions)
        writer.write_collection_of_object_values("events", self.events)
        writer.write_collection_of_object_values("flow", self.flow)
        writer.write_datetime_value("generatedAt", self.generated_at)
        writer.write_collection_of_object_values("gpus", self.gpus)
        writer.write_collection_of_object_values("models", self.models)
        writer.write_collection_of_object_values("nodes", self.nodes)
        writer.write_collection_of_object_values("policies", self.policies)
        writer.write_collection_of_object_values("rollouts", self.rollouts)
        writer.write_str_value("spokeVersion", self.spoke_version)
        writer.write_collection_of_object_values("workloads", self.workloads)
        writer.write_additional_data_value(self.additional_data)
    


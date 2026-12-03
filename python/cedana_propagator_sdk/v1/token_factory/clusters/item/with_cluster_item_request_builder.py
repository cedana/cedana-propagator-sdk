from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .snapshot.snapshot_request_builder import SnapshotRequestBuilder
    from .usage.usage_request_builder import UsageRequestBuilder

class WithCluster_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /v1/token-factory/clusters/{cluster_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCluster_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/v1/token-factory/clusters/{cluster_id}", path_parameters)
    
    @property
    def snapshot(self) -> SnapshotRequestBuilder:
        """
        The snapshot property
        """
        from .snapshot.snapshot_request_builder import SnapshotRequestBuilder

        return SnapshotRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def usage(self) -> UsageRequestBuilder:
        """
        The usage property
        """
        from .usage.usage_request_builder import UsageRequestBuilder

        return UsageRequestBuilder(self.request_adapter, self.path_parameters)
    


from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID
from warnings import warn

if TYPE_CHECKING:
    from ....models.http_error import HttpError
    from ....models.usage_row import UsageRow

class UsageRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /v1/token-factory/usage
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new UsageRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/v1/token-factory/usage{?cluster*,from*,to*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[UsageRequestBuilderGetQueryParameters]] = None) -> Optional[list[UsageRow]]:
        """
        Rows ordered by hour, then cluster and workload.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[list[UsageRow]]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ....models.http_error import HttpError

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": HttpError,
            "XXX": HttpError,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.usage_row import UsageRow

        return await self.request_adapter.send_collection_async(request_info, UsageRow, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[UsageRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Rows ordered by hour, then cluster and workload.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> UsageRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: UsageRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return UsageRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class UsageRequestBuilderGetQueryParameters():
        """
        Rows ordered by hour, then cluster and workload.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "from_":
                return "from"
            if original_name == "cluster":
                return "cluster"
            if original_name == "to":
                return "to"
            return original_name
        
        # Only this cluster's usage.
        cluster: Optional[UUID] = None

        # Hours at or after this instant (default 24 hours before `to`).
        from_: Optional[datetime.datetime] = None

        # Hours before this instant (default now).
        to: Optional[datetime.datetime] = None

    
    @dataclass
    class UsageRequestBuilderGetRequestConfiguration(RequestConfiguration[UsageRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    


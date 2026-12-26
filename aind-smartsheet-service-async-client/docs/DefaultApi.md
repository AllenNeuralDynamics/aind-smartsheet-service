# aind_smartsheet_service_async_client.DefaultApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_exaspim_info**](DefaultApi.md#get_exaspim_info) | **GET** /get_exaspim_info | Get Exaspim Info
[**get_perfusions**](DefaultApi.md#get_perfusions) | **GET** /perfusions | Get Perfusions
[**get_protocols**](DefaultApi.md#get_protocols) | **GET** /protocols | Get Protocols


# **get_exaspim_info**
> ExaSPIMInfo get_exaspim_info(specimen_id)

Get Exaspim Info

## exaSPIM Information endpoint
Returns exaSPIM info for a given specimen_id.

### Example


```python
import aind_smartsheet_service_async_client
from aind_smartsheet_service_async_client.models.exa_spim_info import ExaSPIMInfo
from aind_smartsheet_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_smartsheet_service_async_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
async with aind_smartsheet_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_smartsheet_service_async_client.DefaultApi(api_client)
    specimen_id = '822178' # str | 

    try:
        # Get Exaspim Info
        api_response = await api_instance.get_exaspim_info(specimen_id)
        print("The response of DefaultApi->get_exaspim_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_exaspim_info: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **specimen_id** | **str**|  | 

### Return type

[**ExaSPIMInfo**](ExaSPIMInfo.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_perfusions**
> List[PerfusionsModel] get_perfusions(subject_id=subject_id)

Get Perfusions

## Perfusions
Returns perfusions for a given subject_id.

### Example


```python
import aind_smartsheet_service_async_client
from aind_smartsheet_service_async_client.models.perfusions_model import PerfusionsModel
from aind_smartsheet_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_smartsheet_service_async_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
async with aind_smartsheet_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_smartsheet_service_async_client.DefaultApi(api_client)
    subject_id = '689418' # str |  (optional)

    try:
        # Get Perfusions
        api_response = await api_instance.get_perfusions(subject_id=subject_id)
        print("The response of DefaultApi->get_perfusions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_perfusions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **subject_id** | **str**|  | [optional] 

### Return type

[**List[PerfusionsModel]**](PerfusionsModel.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_protocols**
> List[ProtocolsModel] get_protocols(protocol_name=protocol_name)

Get Protocols

## Protocols
Returns protocols given a name.

### Example


```python
import aind_smartsheet_service_async_client
from aind_smartsheet_service_async_client.models.protocols_model import ProtocolsModel
from aind_smartsheet_service_async_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = aind_smartsheet_service_async_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
async with aind_smartsheet_service_async_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = aind_smartsheet_service_async_client.DefaultApi(api_client)
    protocol_name = 'Tetrahydrofuran and Dichloromethane Delipidation of a Whole Mouse Brain' # str |  (optional)

    try:
        # Get Protocols
        api_response = await api_instance.get_protocols(protocol_name=protocol_name)
        print("The response of DefaultApi->get_protocols:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DefaultApi->get_protocols: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **protocol_name** | **str**|  | [optional] 

### Return type

[**List[ProtocolsModel]**](ProtocolsModel.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


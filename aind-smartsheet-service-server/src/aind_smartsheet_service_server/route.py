"""Module to handle endpoint responses"""

from asyncio import gather, to_thread
from typing import List, Optional

from fastapi import APIRouter, Query, Request, status
from fastapi.openapi.models import Example
from fastapi_cache.decorator import cache

from aind_smartsheet_service_server.configs import settings
from aind_smartsheet_service_server.exaspim_models import (
    EXASPIM_SHEETS,
    ExaSPIMInfo,
)
from aind_smartsheet_service_server.handler import (
    SheetHandler,
    default_row_filter,
)
from aind_smartsheet_service_server.models import (
    FundingModel,
    HealthCheck,
    PerfusionsModel,
    ProtocolsModel,
    SheetFields,
)
from aind_smartsheet_service_server.sheet_cache import fetch_sheet

router = APIRouter()


@cache(expire=600)
async def get_smartsheet(
    sheet_id: int, user_agent: str, access_token: str
) -> dict:
    """
    Download and cache smartsheet object as a json string.
    Parameters
    ----------
    sheet_id : int
    user_agent : str
    access_token : str

    Returns
    -------
    dict or raises Exception
    """

    sheet_fields = await fetch_sheet(
        sheet_id=sheet_id, user_agent=user_agent, access_token=access_token
    )
    return sheet_fields.model_dump(mode="json", exclude_none=True)


async def get_sheet_fields(request: Request, sheet_id: int) -> SheetFields:
    """
    Get a validated sheet from this process's memory, reading it from the
    cache, or downloading it, when it is missing or expired. Validating the
    whole sheet on every request made concurrent requests wait on each
    other.

    Parameters
    ----------
    request : Request
    sheet_id : int

    Returns
    -------
    SheetFields

    """

    async def load() -> SheetFields:
        """Read the sheet from the cache and validate it"""
        raw_sheet = await get_smartsheet(
            sheet_id=sheet_id,
            user_agent=settings.user_agent,
            access_token=settings.access_token.get_secret_value(),
        )
        return await to_thread(SheetFields.model_validate, raw_sheet)

    return await request.app.state.sheet_memory.get(sheet_id, load)


@router.get(
    "/healthcheck",
    tags=["healthcheck"],
    summary="Perform a Health Check",
    response_description="Return HTTP Status Code 200 (OK)",
    status_code=status.HTTP_200_OK,
    response_model=HealthCheck,
    operation_id="get_health",
)
async def get_health() -> HealthCheck:
    """
    ## Endpoint to perform a healthcheck on.

    Returns:
        HealthCheck: Returns a JSON response with the health status
    """
    return HealthCheck()


@router.get(
    "/funding", response_model=List[FundingModel], operation_id="get_funding"
)
async def get_funding(
    request: Request,
    project_name: Optional[str] = Query(
        default=None,
        openapi_examples={
            "default": Example(
                summary="A sample project name",
                description="Example project name for smartsheet",
                value=("Discovery Neuromodulation"),
            )
        },
    ),
    subproject: Optional[str] = Query(
        default=None,
        openapi_examples={
            "default": Example(
                summary="A sample subproject",
                description="Example subproject name",
                value="Subproject 2 Molecular Anatomy Cell Types",
            )
        },
    ),
):
    """
    ## Funding
    Returns funding information for a project_name and subproject.
    """

    sheet_id = settings.funding_id
    sheet_fields = await get_sheet_fields(request, sheet_id)
    handler = SheetHandler(sheet_fields=sheet_fields)
    funding_models: List[FundingModel] = handler.get_parsed_sheet_model(
        model=FundingModel
    )
    filtered_rows = [
        r
        for r in funding_models
        if (
            r.project_name == project_name
            and (subproject is None or r.subproject == subproject)
        )
        or (project_name is None and subproject is None)
    ]
    return filtered_rows


@router.get(
    "/project_names",
    response_model=List[str],
    operation_id="get_project_names",
)
async def get_project_names(request: Request):
    """
    ## Project Names
    Returns a list of project names.
    """
    sheet_id = settings.funding_id
    sheet_fields = await get_sheet_fields(request, sheet_id)
    handler = SheetHandler(sheet_fields=sheet_fields)
    funding_models: List[FundingModel] = handler.get_parsed_sheet_model(
        model=FundingModel
    )
    project_names = set()
    for funding_model in funding_models:
        project_name = funding_model.project_name
        subproject_name = funding_model.subproject
        if project_name is not None and subproject_name is None:
            project_names.add(project_name)
        elif project_name is not None and subproject_name is not None:
            project_names.add(f"{project_name} - {subproject_name}")
    sorted_names = sorted(list(set(project_names)))
    return sorted_names


@router.get(
    "/protocols",
    response_model=List[ProtocolsModel],
    operation_id="get_protocols",
)
async def get_protocols(
    request: Request,
    protocol_name: Optional[str] = Query(
        default=None,
        openapi_examples={
            "default": Example(
                summary="A sample protocol name",
                description="Example protocol name",
                value=(
                    "Tetrahydrofuran and Dichloromethane Delipidation of a "
                    "Whole Mouse Brain"
                ),
            )
        },
    ),
):
    """
    ## Protocols
    Returns protocols given a name.
    """
    sheet_id = settings.protocols_id
    sheet_fields = await get_sheet_fields(request, sheet_id)
    handler = SheetHandler(
        sheet_fields=sheet_fields,
        row_filter=lambda row: default_row_filter(
            row=row,
            column_id=(
                None
                if protocol_name is None
                else int(
                    ProtocolsModel.model_fields[
                        "protocol_name"
                    ].validation_alias
                )
            ),
            column_display_value=protocol_name,
        ),
    )
    parsed_models = handler.get_parsed_sheet_model(model=ProtocolsModel)
    return parsed_models


@router.get(
    "/perfusions",
    response_model=List[PerfusionsModel],
    operation_id="get_perfusions",
)
async def get_perfusions(
    request: Request,
    subject_id: Optional[str] = Query(
        default=None,
        openapi_examples={
            "default": Example(
                summary="A sample subject id",
                description="Example subject id",
                value="689418",
            )
        },
    ),
):
    """
    ## Perfusions
    Returns perfusions for a given subject_id.
    """
    sheet_id = settings.perfusions_id
    sheet_fields = await get_sheet_fields(request, sheet_id)
    handler = SheetHandler(
        sheet_fields=sheet_fields,
        row_filter=lambda row: default_row_filter(
            row=row,
            column_id=(
                None
                if subject_id is None
                else int(
                    PerfusionsModel.model_fields["subject_id"].validation_alias
                )
            ),
            column_display_value=subject_id,
        ),
    )
    parsed_models = handler.get_parsed_sheet_model(model=PerfusionsModel)
    return parsed_models


@router.get(
    "/get_exaspim_info",
    response_model=ExaSPIMInfo,
    response_model_exclude_none=True,
    operation_id="get_exaspim_info",
)
async def get_exaspim_info(
    request: Request,
    specimen_id: str = Query(
        ...,
        openapi_examples={
            "default": Example(
                summary="An example specimen ID",
                description="Example specimen ID",
                value="822178",
            )
        },
    ),
):
    """
    ## exaSPIM Information endpoint
    Returns exaSPIM info for a given specimen_id.
    """
    sheet_index_cache = request.app.state.sheet_index_cache
    indexes = await gather(
        *[
            sheet_index_cache.get(sheet_id=sheet_id, column_id=column_id)
            for sheet_id, _, column_id in EXASPIM_SHEETS
        ]
    )
    mouse_tracker_info, sample_tracking_info, imaging_queue_info, qc_info = [
        [model.model_validate(row) for row in index.get(specimen_id, [])]
        for index, (_, model, _) in zip(indexes, EXASPIM_SHEETS)
    ]
    return ExaSPIMInfo(
        mouse_tracker_info=mouse_tracker_info,
        sample_tracking_info=sample_tracking_info,
        imaging_queue_info=imaging_queue_info,
        qc_sheet_info=qc_info,
    )

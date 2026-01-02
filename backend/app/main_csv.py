# from fastapi import FastAPI, HTTPException, Query
# from fastapi.middleware.cors import CORSMiddleware
# from typing import List
# import logging
# import os
# import sys
# import pandas as pd
# import gc
# from pathlib import Path
# from dotenv import load_dotenv

# # -------------------------------------------------------------------
# # Path & environment setup
# # -------------------------------------------------------------------

# current_dir = Path(__file__).parent
# backend_dir = current_dir.parent
# project_root = backend_dir.parent

# sys.path.insert(0, str(project_root))
# sys.path.insert(0, str(backend_dir))

# load_dotenv()

# # -------------------------------------------------------------------
# # Logging
# # -------------------------------------------------------------------

# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)

# # -------------------------------------------------------------------
# # Imports (same schemas as DB API)
# # -------------------------------------------------------------------

# from app.models.schemas import BSKMaster, ServiceMaster, DEOMaster, Provision

# from app.data_loader import load_csv_data

# # -------------------------------------------------------------------
# # FastAPI app (same metadata style)
# # -------------------------------------------------------------------

# app = FastAPI(
#     title="BSK Training Optimization API",
#     description="API for AI-Assisted Training Optimization System (CSV Backend)",
#     version="1.0.0",
# )

# # -------------------------------------------------------------------
# # CORS (same as main.py)
# # -------------------------------------------------------------------

# allowed_origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"] if "*" in allowed_origins else allowed_origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # -------------------------------------------------------------------
# # Startup event (mirrors main.py, minus DB)
# # -------------------------------------------------------------------


# @app.on_event("startup")
# async def startup_event():
#     logger.info("🚀 Starting BSK Training Optimization API (CSV mode)")
#     gc.collect()
#     logger.info("Environment: CSV")
#     logger.info("✅ Application startup complete")


# # -------------------------------------------------------------------
# # Helpers
# # -------------------------------------------------------------------


# def get_csv_data():
#     data = load_csv_data()
#     if data is None:
#         raise HTTPException(status_code=500, detail="CSV data not available")
#     return data


# # -------------------------------------------------------------------
# # Root & health (same paths)
# # -------------------------------------------------------------------


# @app.get("/")
# def read_root():
#     return {
#         "message": "Welcome to BSK Training Optimization API",
#         "status": "online",
#         "version": "1.0.0",
#         "environment": "csv",
#     }


# @app.get("/health")
# def health_check():
#     return {"status": "healthy", "environment": "csv"}


# # -------------------------------------------------------------------
# # BSK Master endpoints (IDENTICAL PATHS)
# # -------------------------------------------------------------------

# # @app.get("/bsk/", response_model=List[BSKMaster])
# # def get_bsk_list(skip: int = 0, limit: int = Query(None)):
# #     df = get_csv_data()["bsks"]
# #     result = df.iloc[skip: skip + limit if limit else None]
# #     return result.to_dict(orient="records")


# # @app.get("/bsk/{bsk_code}", response_model=BSKMaster)
# # def get_bsk(bsk_code: str):
# #     df = get_csv_data()["bsks"]
# #     match = df[df["bsk_code"] == bsk_code]
# #     if match.empty:
# #         raise HTTPException(status_code=404, detail="BSK not found")
# #     return match.iloc[0].to_dict()
# @app.get("/bsk/", response_model=List[BSKMaster])
# def get_bsk_list(skip: int = 0, limit: int = Query(None)):
#     df = get_csv_data()["bsks"]

#     df = normalize_and_cast(
#         df,
#         cast_to_str=[
#             "gp_ward_distance",
#             "bsk_lat",
#             "bsk_long",
#             "bsk_account_no",
#             "bsk_landline_no",
#             "pin",
#         ],
#     )

#     result = df.iloc[skip : skip + limit if limit else None]
#     return result.to_dict(orient="records")


# # -------------------------------------------------------------------
# # Service Master endpoints
# # -------------------------------------------------------------------


# # @app.get("/services/", response_model=List[ServiceMaster])
# # def get_services(skip: int = 0, limit: int = Query(None)):
# #     df = get_csv_data()["services"]
# #     result = df.iloc[skip : skip + limit if limit else None]
# #     return result.to_dict(orient="records")


# # @app.get("/services/{service_id}", response_model=ServiceMaster)
# # def get_service(service_id: int):
# #     df = get_csv_data()["services"]
# #     match = df[df["service_id"] == service_id]
# #     if match.empty:
# #         raise HTTPException(status_code=404, detail="Service not found")
# #     return match.iloc[0].to_dict()
# @app.get("/services/", response_model=List[ServiceMaster])
# def get_services(skip: int = 0, limit: int = Query(None)):
#     df = get_csv_data()["services"].copy()

#     # 🔑 Fix department_id
#     if "department_id" in df.columns:
#         df["department_id"] = df["department_id"].replace("", None)

#     df = normalize_and_cast(
#         df,
#         cast_to_str=[
#             "service_code" if "service_code" in df.columns else None
#         ]
#     )

#     result = df.iloc[skip: skip + limit if limit else None]
#     return result.to_dict(orient="records")
# @app.get("/services/{service_id}", response_model=ServiceMaster)
# def get_service(service_id: int):
#     df = get_csv_data()["services"].copy()

#     if "department_id" in df.columns:
#         df["department_id"] = df["department_id"].replace("", None)

#     match = df[df["service_id"] == service_id]
#     if match.empty:
#         raise HTTPException(status_code=404, detail="Service not found")

#     return match.iloc[0].to_dict()


# # -------------------------------------------------------------------
# # DEO Master endpoints
# # -------------------------------------------------------------------


# # @app.get("/deo/", response_model=List[DEOMaster])
# # def get_deo_list(skip: int = 0, limit: int = Query(None)):
# #     df = get_csv_data()["deos"]
# #     result = df.iloc[skip : skip + limit if limit else None]
# #     return result.to_dict(orient="records")
# @app.get("/deo/", response_model=List[DEOMaster])
# def get_deo_list(skip: int = 0, limit: int = Query(None)):
#     data = get_csv_data()

#     deos_df = data["deos"]
#     bsks_df = data["bsks"]

#     # 🔑 Enrich DEO with bsk_code (DB parity)
#     df = enrich_deos_with_bsk(deos_df, bsks_df)

#     # 🔧 Normalize + cast types
#     df = normalize_and_cast(
#         df,
#         cast_to_str=[
#             "agent_code",
#             "agent_phone",
#             "agent_email",
#             "bsk_post",
#             "bsk_code"
#         ]
#     )

#     result = df.iloc[skip: skip + limit if limit else None]
#     return result.to_dict(orient="records")


# # @app.get("/deo/{agent_id}", response_model=DEOMaster)
# # def get_deo(agent_id: int):
# #     df = get_csv_data()["deos"]
# #     match = df[df["agent_id"] == agent_id]
# #     if match.empty:
# #         raise HTTPException(status_code=404, detail="DEO not found")
# #     return match.iloc[0].to_dict()
# @app.get("/deo/{agent_id}", response_model=DEOMaster)
# def get_deo(agent_id: int):
#     data = get_csv_data()

#     deos_df = data["deos"]
#     bsks_df = data["bsks"]

#     df = enrich_deos_with_bsk(deos_df, bsks_df)

#     df = normalize_and_cast(
#         df,
#         cast_to_str=[
#             "agent_code",
#             "agent_phone",
#             "agent_email",
#             "bsk_post",
#             "bsk_code"
#         ]
#     )

#     match = df[df["agent_id"] == agent_id]
#     if match.empty:
#         raise HTTPException(status_code=404, detail="DEO not found")

#     return match.iloc[0].to_dict()


# # -------------------------------------------------------------------
# # Provision endpoints
# # -------------------------------------------------------------------


# # @app.get("/provisions/", response_model=List[Provision])
# # def get_provisions(skip: int = 0, limit: int = Query(None)):
# #     df = get_csv_data()["provisions"]
# #     result = df.iloc[skip : skip + limit if limit else None]
# #     return result.to_dict(orient="records")


# # @app.get("/provisions/{customer_id}", response_model=Provision)
# # def get_provision(customer_id: str):
# #     df = get_csv_data()["provisions"]
# #     match = df[df["customer_id"] == customer_id]
# #     if match.empty:
# #         raise HTTPException(status_code=404, detail="Provision not found")
# #     return match.iloc[0].to_dict()
# @app.get("/provisions/", response_model=List[Provision])
# def get_provisions(skip: int = 0, limit: int = Query(None)):
#     df = get_csv_data()["provisions"]

#     df = normalize_and_cast(
#         df,
#         cast_to_str=[
#             "customer_phone",
#             "service_id",
#             "docket_no"   # 🔑 REQUIRED FIX
#         ]
#     )

#     result = df.iloc[skip: skip + limit if limit else None]
#     return result.to_dict(orient="records")

# @app.get("/provisions/{customer_id}", response_model=Provision)
# def get_provision(customer_id: str):
#     df = get_csv_data()["provisions"]

#     df = normalize_and_cast(
#         df,
#         cast_to_str=[
#             "customer_phone",
#             "service_id",
#             "docket_no"   # 🔑 REQUIRED FIX
#         ]
#     )

#     match = df[df["customer_id"] == customer_id]
#     if match.empty:
#         raise HTTPException(status_code=404, detail="Provision not found")

#     return match.iloc[0].to_dict()


# # -------------------------------------------------------------------
# # Underperforming BSKs (CSV analytics, same path)
# # -------------------------------------------------------------------


# @app.get("/underperforming_bsks/")
# def get_underperforming_bsks(num_bsks: int = 50, sort_order: str = "asc"):
#     try:
#         from ai_service.bsk_analytics import find_underperforming_bsks

#         data = get_csv_data()

#         bsks_df = data["bsks"]
#         provisions_df = data["provisions"]
#         deos_df = data["deos"]
#         services_df = data["services"]

#         result_df = find_underperforming_bsks(
#             bsks_df, provisions_df, deos_df, services_df
#         )

#         ascending = sort_order == "asc"
#         result_df = result_df.sort_values("score", ascending=ascending).head(num_bsks)

#         return result_df.to_dict(orient="records")

#     except Exception as e:
#         logger.error(f"Error in get_underperforming_bsks: {e}")
#         raise HTTPException(status_code=500, detail=str(e))


# # -------------------------------------------------------------------
# # Helpers for data enrichment
# # -------------------------------------------------------------------
# def enrich_deos_with_bsk(deos_df: pd.DataFrame, bsks_df: pd.DataFrame):
#     """
#     Enrich DEO data with canonical bsk_code.
#     Resolves bsk_code_x / bsk_code_y collisions.
#     """

#     deos_df = deos_df.copy()
#     bsks_df = bsks_df.copy()

#     # Normalize join key
#     deos_df["bsk_id"] = deos_df["bsk_id"].astype(str)
#     bsks_df["bsk_id"] = bsks_df["bsk_id"].astype(str)

#     merged = deos_df.merge(
#         bsks_df[["bsk_id", "bsk_code"]],
#         on="bsk_id",
#         how="left",
#         suffixes=("_deo", "_bsk")
#     )

#     # 🔑 Resolve bsk_code properly
#     if "bsk_code_bsk" in merged.columns:
#         merged["bsk_code"] = merged["bsk_code_bsk"]
#     elif "bsk_code_deo" in merged.columns:
#         merged["bsk_code"] = merged["bsk_code_deo"]
#     else:
#         merged["bsk_code"] = None

#     # Fallback: derive from agent_code if still missing
#     if "agent_code" in merged.columns:
#         merged["bsk_code"] = merged["bsk_code"].fillna(
#             merged["agent_code"].str.rsplit("/", n=1).str[0]
#         )

#     # Drop merge artifacts
#     merged.drop(
#         columns=[c for c in merged.columns if c.startswith("bsk_code_")],
#         inplace=True,
#         errors="ignore"
#     )

#     return merged


# def normalize_and_cast(df: pd.DataFrame, cast_to_str: list[str]):
#     """
#     - Replace NaN with None
#     - Cast selected columns to string (to satisfy Pydantic schemas)
#     """
#     df = df.where(pd.notnull(df), None)

#     for col in cast_to_str:
#         if col in df.columns:
#             df[col] = df[col].apply(lambda x: str(x) if x is not None else None)

#     return df
# -------------------------------------------------------------------


from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import logging
import os
import sys
import pandas as pd
import gc
from pathlib import Path
from dotenv import load_dotenv

# -------------------------------------------------------------------
# Path & environment setup
# -------------------------------------------------------------------

current_dir = Path(__file__).parent
backend_dir = current_dir.parent
project_root = backend_dir.parent

sys.path.insert(0, str(project_root))
sys.path.insert(0, str(backend_dir))

load_dotenv()

# -------------------------------------------------------------------
# Logging
# -------------------------------------------------------------------

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -------------------------------------------------------------------
# Imports (same schemas as DB API)
# -------------------------------------------------------------------

from app.models.schemas import BSKMaster, ServiceMaster, DEOMaster, Provision
from app.data_loader import load_csv_data

# -------------------------------------------------------------------
# FastAPI app (same metadata style)
# -------------------------------------------------------------------

app = FastAPI(
    title="BSK Training Optimization API",
    description="API for AI-Assisted Training Optimization System (CSV Backend)",
    version="1.0.0",
)

# -------------------------------------------------------------------
# CORS (same as main.py)
# -------------------------------------------------------------------

allowed_origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if "*" in allowed_origins else allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------------------------
# Startup event (mirrors main.py, minus DB)
# -------------------------------------------------------------------


@app.on_event("startup")
async def startup_event():
    logger.info("🚀 Starting BSK Training Optimization API (CSV mode)")
    gc.collect()
    logger.info("Environment: CSV")
    logger.info("✅ Application startup complete")


# -------------------------------------------------------------------
# Helpers
# -------------------------------------------------------------------


def get_csv_data():
    data = load_csv_data()
    if data is None:
        raise HTTPException(status_code=500, detail="CSV data not available")
    return data


# -------------------------------------------------------------------
# Root & health (same paths)
# -------------------------------------------------------------------


@app.get("/")
def read_root():
    return {
        "message": "Welcome to BSK Training Optimization API",
        "status": "online",
        "version": "1.0.0",
        "environment": "csv",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy", "environment": "csv"}


# -------------------------------------------------------------------
# BSK Master endpoints (FIXED)
# -------------------------------------------------------------------


@app.get("/bsk/", response_model=List[BSKMaster])
def get_bsk_list(skip: int = 0, limit: int = Query(None)):
    """Get list of BSKs with pagination"""
    try:
        df = get_csv_data()["bsks"]

        df = normalize_and_cast(
            df,
            cast_to_str=[
                "gp_ward_distance",
                "bsk_lat",
                "bsk_long",
                "bsk_account_no",
                "bsk_landline_no",
                "pin",
                "bsk_code",  # ✅ Added
            ],
        )

        result = df.iloc[skip : skip + limit if limit else None]
        return result.to_dict(orient="records")

    except Exception as e:
        logger.error(f"Error in get_bsk_list: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to fetch BSKs: {str(e)}")


@app.get("/bsk/{bsk_code}", response_model=BSKMaster)
def get_bsk(bsk_code: str):
    """Get a specific BSK by code - ✅ FIXED: Now active"""
    try:
        df = get_csv_data()["bsks"]

        df = normalize_and_cast(
            df,
            cast_to_str=[
                "gp_ward_distance",
                "bsk_lat",
                "bsk_long",
                "bsk_account_no",
                "bsk_landline_no",
                "pin",
                "bsk_code",
            ],
        )

        match = df[df["bsk_code"] == bsk_code]

        if match.empty:
            raise HTTPException(
                status_code=404, detail=f"BSK with code '{bsk_code}' not found"
            )

        return match.iloc[0].to_dict()

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_bsk: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to fetch BSK: {str(e)}")


# -------------------------------------------------------------------
# Service Master endpoints (FIXED)
# -------------------------------------------------------------------


@app.get("/services/", response_model=List[ServiceMaster])
def get_services(skip: int = 0, limit: int = Query(None)):
    """Get list of services with pagination"""
    try:
        df = get_csv_data()["services"].copy()

        # 🔒 Fix department_id (handle empty strings)
        if "department_id" in df.columns:
            df["department_id"] = df["department_id"].replace("", None)
            df["department_id"] = df["department_id"].replace("nan", None)

        df = normalize_and_cast(
            df, cast_to_str=["service_code" if "service_code" in df.columns else None]
        )

        result = df.iloc[skip : skip + limit if limit else None]
        return result.to_dict(orient="records")

    except Exception as e:
        logger.error(f"Error in get_services: {e}")
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch services: {str(e)}"
        )


@app.get("/services/{service_id}", response_model=ServiceMaster)
def get_service(service_id: int):
    """Get a specific service by ID"""
    try:
        df = get_csv_data()["services"].copy()

        if "department_id" in df.columns:
            df["department_id"] = df["department_id"].replace("", None)
            df["department_id"] = df["department_id"].replace("nan", None)

        match = df[df["service_id"] == service_id]

        if match.empty:
            raise HTTPException(
                status_code=404, detail=f"Service with ID {service_id} not found"
            )

        return match.iloc[0].to_dict()

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_service: {e}")
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch service: {str(e)}"
        )


# -------------------------------------------------------------------
# DEO Master endpoints (FIXED)
# -------------------------------------------------------------------


@app.get("/deo/", response_model=List[DEOMaster])
def get_deo_list(skip: int = 0, limit: int = Query(None)):
    """Get list of DEOs with BSK enrichment"""
    try:
        data = get_csv_data()

        deos_df = data["deos"]
        bsks_df = data["bsks"]

        # ✅ Verify DEO data has required columns
        required_cols = ["bsk_id"]
        missing_cols = [col for col in required_cols if col not in deos_df.columns]

        if missing_cols:
            logger.error(f"DEO CSV missing columns: {missing_cols}")
            raise HTTPException(
                status_code=500,
                detail=f"DEO data missing required columns: {missing_cols}. Check deo_master.csv structure.",
            )

        # 🔒 Enrich DEO with bsk_code (DB parity)
        df = enrich_deos_with_bsk(deos_df, bsks_df)

        # 🔧 Normalize + cast types
        df = normalize_and_cast(
            df,
            cast_to_str=[
                "agent_code",
                "agent_phone",
                "agent_email",
                "bsk_post",
                "bsk_code",
            ],
        )

        result = df.iloc[skip : skip + limit if limit else None]
        return result.to_dict(orient="records")

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_deo_list: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to fetch DEOs: {str(e)}")


@app.get("/deo/{agent_id}", response_model=DEOMaster)
def get_deo(agent_id: int):
    """Get a specific DEO by agent ID"""
    try:
        data = get_csv_data()

        deos_df = data["deos"]
        bsks_df = data["bsks"]

        # ✅ Check for agent_id column
        if "agent_id" not in deos_df.columns:
            raise HTTPException(
                status_code=500,
                detail="DEO data missing 'agent_id' column. Check deo_master.csv structure.",
            )

        df = enrich_deos_with_bsk(deos_df, bsks_df)

        df = normalize_and_cast(
            df,
            cast_to_str=[
                "agent_code",
                "agent_phone",
                "agent_email",
                "bsk_post",
                "bsk_code",
            ],
        )

        match = df[df["agent_id"] == agent_id]

        if match.empty:
            raise HTTPException(
                status_code=404, detail=f"DEO with agent_id {agent_id} not found"
            )

        return match.iloc[0].to_dict()

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_deo: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to fetch DEO: {str(e)}")


# -------------------------------------------------------------------
# Provision endpoints (FIXED)
# -------------------------------------------------------------------


@app.get("/provisions/", response_model=List[Provision])
def get_provisions(skip: int = 0, limit: int = Query(None)):
    """Get list of provisions with pagination"""
    try:
        df = get_csv_data()["provisions"]

        df = normalize_and_cast(
            df, cast_to_str=["customer_phone", "service_id", "docket_no"]
        )

        result = df.iloc[skip : skip + limit if limit else None]
        return result.to_dict(orient="records")

    except Exception as e:
        logger.error(f"Error in get_provisions: {e}")
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch provisions: {str(e)}"
        )


@app.get("/provisions/{customer_id}", response_model=Provision)
def get_provision(customer_id: str):
    """Get a specific provision by customer ID"""
    try:
        df = get_csv_data()["provisions"]

        df = normalize_and_cast(
            df, cast_to_str=["customer_phone", "service_id", "docket_no"]
        )

        match = df[df["customer_id"] == customer_id]

        if match.empty:
            raise HTTPException(
                status_code=404,
                detail=f"Provision for customer_id '{customer_id}' not found",
            )

        return match.iloc[0].to_dict()

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_provision: {e}")
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch provision: {str(e)}"
        )


# -------------------------------------------------------------------
# Underperforming BSKs (CSV analytics, same path)
# -------------------------------------------------------------------


@app.get("/underperforming_bsks/")
def get_underperforming_bsks(num_bsks: int = 50, sort_order: str = "asc"):
    """Get underperforming BSKs based on analytics"""
    try:
        from ai_service.bsk_analytics import find_underperforming_bsks

        data = get_csv_data()

        bsks_df = data["bsks"]
        provisions_df = data["provisions"]
        deos_df = data["deos"]
        services_df = data["services"]

        result_df = find_underperforming_bsks(
            bsks_df, provisions_df, deos_df, services_df
        )

        ascending = sort_order == "asc"
        result_df = result_df.sort_values("score", ascending=ascending).head(num_bsks)

        return result_df.to_dict(orient="records")

    except Exception as e:
        logger.error(f"Error in get_underperforming_bsks: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# -------------------------------------------------------------------
# Helper functions (FIXED)
# -------------------------------------------------------------------


def enrich_deos_with_bsk(deos_df: pd.DataFrame, bsks_df: pd.DataFrame):
    """
    Enrich DEO data with canonical bsk_code.
    Resolves bsk_code_x / bsk_code_y collisions.

    ✅ FIXED: Added validation and better error handling
    """
    deos_df = deos_df.copy()
    bsks_df = bsks_df.copy()

    # ✅ Validate required columns
    if "bsk_id" not in deos_df.columns:
        logger.warning("DEO data missing 'bsk_id' column - cannot enrich with BSK data")
        deos_df["bsk_code"] = None
        return deos_df

    # Normalize join key
    deos_df["bsk_id"] = deos_df["bsk_id"].astype(str)
    bsks_df["bsk_id"] = bsks_df["bsk_id"].astype(str)

    merged = deos_df.merge(
        bsks_df[["bsk_id", "bsk_code"]],
        on="bsk_id",
        how="left",
        suffixes=("_deo", "_bsk"),
    )

    # 🔒 Resolve bsk_code properly
    if "bsk_code_bsk" in merged.columns:
        merged["bsk_code"] = merged["bsk_code_bsk"]
    elif "bsk_code_deo" in merged.columns:
        merged["bsk_code"] = merged["bsk_code_deo"]
    else:
        merged["bsk_code"] = None

    # Fallback: derive from agent_code if still missing
    if "agent_code" in merged.columns:
        merged["bsk_code"] = merged["bsk_code"].fillna(
            merged["agent_code"].str.rsplit("/", n=1).str[0]
        )

    # Drop merge artifacts
    merged.drop(
        columns=[c for c in merged.columns if c.startswith("bsk_code_")],
        inplace=True,
        errors="ignore",
    )

    return merged


def normalize_and_cast(df: pd.DataFrame, cast_to_str: list):
    """
    - Replace NaN with None
    - Cast selected columns to string (to satisfy Pydantic schemas)

    ✅ FIXED: Added None filtering and better type handling
    """
    df = df.where(pd.notnull(df), None)

    for col in cast_to_str:
        if col is not None and col in df.columns:
            # ✅ Handle different data types properly
            df[col] = df[col].apply(
                lambda x: str(x) if x is not None and pd.notna(x) else None
            )

    return df

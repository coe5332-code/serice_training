# import os

# DATA_SOURCE = os.getenv("DATA_SOURCE", "csv").lower()


# def get_all_data():
#     """
#     Returns:
#     services_df, bsk_df, deos_df, provisions_df
#     """

#     if DATA_SOURCE == "csv":
#         from backend.app.data_loader import load_csv_data

#         data = load_csv_data()
#         if data is None:
#             raise RuntimeError("CSV data could not be loaded")

#         return (
#             data["services"],
#             data["bsks"],
#             data["deos"],
#             data["provisions"],
#         )

#     elif DATA_SOURCE == "db":
#         from ai_service.database_service import fetch_all_data_for_recommendations

#         data = fetch_all_data_for_recommendations()
#         return (
#             data["services_df"],
#             data["bsk_df"],
#             data["deos_df"],
#             data["provisions_df"],
#         )

#     else:
#         raise ValueError(f"Invalid DATA_SOURCE: {DATA_SOURCE}")



import os
import sys
from pathlib import Path

DATA_SOURCE = os.getenv("DATA_SOURCE", "csv").lower()

def get_all_data():
    """
    Returns: services_df, bsk_df, deos_df, provisions_df
    Works in both local and Render environments
    """
    
    if DATA_SOURCE == "csv":
        # ✅ CRITICAL: Dynamic import based on environment
        try:
            # Try Render-style import first
            sys.path.insert(0, '/opt/render/project/src')
            from backend.app.data_loader import load_csv_data
        except ImportError:
            # Fallback to local import
            try:
                from backend.app.data_loader import load_csv_data
            except ImportError:
                # Last resort - relative import
                current_dir = Path(__file__).parent
                backend_dir = current_dir.parent / 'backend'
                sys.path.insert(0, str(backend_dir))
                from app.data_loader import load_csv_data
        
        data = load_csv_data()
        if data is None:
            raise RuntimeError("CSV data could not be loaded")
        
        return (
            data["services"],
            data["bsks"],
            data["deos"],
            data["provisions"],
        )
    
    elif DATA_SOURCE == "db":
        from ai_service.database_service import fetch_all_data_for_recommendations
        data = fetch_all_data_for_recommendations()
        return (
            data["services_df"],
            data["bsk_df"],
            data["deos_df"],
            data["provisions_df"],
        )
    
    else:
        raise ValueError(f"Invalid DATA_SOURCE: {DATA_SOURCE}")
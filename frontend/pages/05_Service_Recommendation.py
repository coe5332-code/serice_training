###################################################################
# Original pipeline includes semantic embeddings and vector DB,
###################################################################
# """
# Service Recommendation Page - CSV Mode
# Save as: frontend/pages/05_Service_Recommendation.py
# """
# import streamlit as st
# import pandas as pd
# import sys
# import os
# from pathlib import Path
# import numpy as np
# from sklearn.cluster import KMeans
# import pydeck as pdk
# import warnings

# warnings.filterwarnings("ignore")

# # Add project paths
# project_root = Path(__file__).parent.parent.parent
# sys.path.insert(0, str(project_root))

# # Set CSV mode
# os.environ["DATA_SOURCE"] = "csv"

# st.set_page_config(page_title="Service Recommendation", page_icon="🚀", layout="wide")
"""
Service Recommendation Page - CSV Mode
"""
# import streamlit as st
# import pandas as pd
# import sys
# import os
# from pathlib import Path
# import numpy as np
# from sklearn.cluster import KMeans
# import pydeck as pdk
# import warnings

# warnings.filterwarnings("ignore")

# # ✅ CRITICAL: Set paths for both local and Render
# project_root = Path(__file__).parent.parent.parent
# sys.path.insert(0, str(project_root))

# # Add multiple possible paths
# sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
# sys.path.insert(0, '/opt/render/project/src')

# # Set CSV mode
# os.environ["DATA_SOURCE"] = "csv"

# st.set_page_config(
#     page_title="Service Recommendation",
#     page_icon="🚀",
#     layout="wide"
# )

# # ... rest of your existing code stays the same ...
# # ============================================================================
# # LOAD DEPENDENCIES
# # ============================================================================


# @st.cache_resource
# def load_ai_modules():
#     """Load AI service modules once"""
#     try:
#         from ai_service.data_provider import get_all_data
#         from ai_service.service_recommendation import (
#             recommend_bsk_for_service,
#             initialize_service_embeddings,
#             get_embedding_stats,
#         )

#         return {
#             "get_all_data": get_all_data,
#             "recommend": recommend_bsk_for_service,
#             "init_embeddings": initialize_service_embeddings,
#             "get_stats": get_embedding_stats,
#             "available": True,
#             "error": None,
#         }
#     except Exception as e:
#         return {"available": False, "error": str(e)}


# modules = load_ai_modules()

# # Check if modules loaded successfully
# if not modules["available"]:
#     st.error(f"❌ Failed to load AI modules: {modules['error']}")
#     st.info("Please ensure:")
#     st.code(
#         """
# 1. You're running from the project root
# 2. CSV files are in the data/ directory
# 3. All dependencies are installed: pip install -r requirements.txt
#     """
#     )
#     st.stop()

# # ============================================================================
# # LOAD DATA
# # ============================================================================


# @st.cache_data
# def load_csv_data():
#     """Load all CSV data with caching"""
#     try:
#         services_df, bsk_df, deos_df, provisions_df = modules["get_all_data"]()

#         # Validate data
#         if any(df is None or df.empty for df in [services_df, bsk_df, provisions_df]):
#             return None, "One or more dataframes is empty or None"

#         return {
#             "services": services_df,
#             "bsks": bsk_df,
#             "deos": deos_df,
#             "provisions": provisions_df,
#         }, None

#     except Exception as e:
#         return None, str(e)


# data, error = load_csv_data()

# if data is None:
#     st.error(f"❌ Failed to load CSV data: {error}")
#     st.info("Check that the following files exist in the data/ directory:")
#     st.code(
#         """
# - service_master.csv
# - bsk_master.csv
# - deo_master.csv
# - provision.csv
#     """
#     )
#     st.stop()

# # ============================================================================
# # SESSION STATE
# # ============================================================================

# if "recommendations" not in st.session_state:
#     st.session_state.recommendations = None
# if "similar_services" not in st.session_state:
#     st.session_state.similar_services = None
# if "embeddings_ready" not in st.session_state:
#     st.session_state.embeddings_ready = False
# if "current_page" not in st.session_state:
#     st.session_state.current_page = 1

# # ============================================================================
# # HELPER FUNCTIONS
# # ============================================================================


# def get_color_rgba(score):
#     """Return RGBA color based on score"""
#     if score >= 0.7:
#         return [46, 204, 113, 220]  # Green
#     elif score >= 0.4:
#         return [241, 196, 15, 220]  # Yellow
#     else:
#         return [231, 76, 60, 220]  # Red


# # ============================================================================
# # MAIN UI
# # ============================================================================

# st.title("🚀 Service Recommendation System")
# st.markdown(
#     "Find the best BSK centers for launching new services using AI-powered recommendations"
# )
# st.divider()

# # Status Panel
# st.subheader("📊 System Status")

# col1, col2, col3, col4 = st.columns(4)

# with col1:
#     st.metric("📋 Services", f"{len(data['services']):,}")

# with col2:
#     st.metric("🏢 BSK Centers", f"{len(data['bsks']):,}")

# with col3:
#     st.metric("📦 Provisions", f"{len(data['provisions']):,}")

# with col4:
#     try:
#         stats = modules["get_stats"]()
#         embedding_count = stats.get("total_services", 0)
#         if embedding_count > 0:
#             st.session_state.embeddings_ready = True
#             st.metric("🧠 Embeddings", f"{embedding_count:,}")
#         else:
#             st.metric("🧠 Embeddings", "Not Ready")
#     except:
#         st.metric("🧠 Embeddings", "Not Ready")

# # Embedding initialization section
# if not st.session_state.embeddings_ready:
#     st.info(
#         "💡 **Embeddings not initialized.** Embeddings improve recommendation quality by understanding semantic meaning."
#     )

#     col1, col2 = st.columns([3, 1])
#     with col1:
#         st.write(
#             "Without embeddings, recommendations are based on keyword matching and usage patterns only."
#         )
#     with col2:
#         if st.button(
#             "🔄 Initialize Embeddings", type="secondary", width='stretch'
#         ):
#             with st.spinner("Initializing embeddings... This may take 1-2 minutes."):
#                 try:
#                     modules["init_embeddings"](data["services"], force_rebuild=True)
#                     st.session_state.embeddings_ready = True
#                     st.success("✅ Embeddings initialized successfully!")
#                     st.rerun()
#                 except Exception as e:
#                     st.error(f"❌ Failed to initialize embeddings: {e}")

# st.divider()

# # ============================================================================
# # INPUT FORM
# # ============================================================================

# st.subheader("📝 New Service Details")

# with st.form("service_input_form"):
#     col1, col2 = st.columns([2, 1])

#     with col1:
#         service_name = st.text_input(
#             "Service Name *",
#             placeholder="e.g., Digital Ration Card Application",
#             help="Enter the name of the new government service",
#         )

#     with col2:
#         service_type = st.text_input(
#             "Service Type",
#             value="Government Service",
#             placeholder="e.g., Certification, Application",
#             help="Optional: Category or type of service",
#         )

#     service_desc = st.text_area(
#         "Service Description *",
#         placeholder="Provide a detailed description of the service, including who it's for, what documents are needed, and any other relevant information...",
#         height=120,
#         help="More detailed descriptions lead to better recommendations",
#     )

#     st.markdown("##### ⚙️ Recommendation Options")

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         use_embeddings = st.checkbox(
#             "Use semantic embeddings",
#             value=st.session_state.embeddings_ready,
#             disabled=not st.session_state.embeddings_ready,
#             help="Better quality recommendations using AI understanding (requires initialization)",
#         )

#     with col2:
#         top_n = st.number_input(
#             "Number of recommendations",
#             min_value=5,
#             max_value=500,
#             value=100,
#             step=5,
#             help="How many BSKs to recommend",
#         )

#     with col3:
#         st.write("")  # Spacing
#         st.write("")  # Spacing

#     submitted = st.form_submit_button(
#         "🎯 Get Recommendations", type="primary", width='stretch'
#     )

# # ============================================================================
# # PROCESS FORM SUBMISSION
# # ============================================================================

# if submitted:
#     # Validation
#     if not service_name.strip() or not service_desc.strip():
#         st.error("❌ Please provide both service name and description")
#     else:
#         with st.spinner("🤖 Analyzing services and generating recommendations..."):
#             try:
#                 # Prepare input
#                 new_service = {
#                     "service_name": service_name.strip(),
#                     "service_type": service_type.strip(),
#                     "service_desc": service_desc.strip(),
#                 }

#                 # Generate recommendations
#                 result = modules["recommend"](
#                     new_service=new_service,
#                     services_df=data["services"],
#                     provisions_df=data["provisions"],
#                     bsk_df=data["bsks"],
#                     top_n=top_n,
#                     target_location=None,
#                     use_precomputed_embeddings=use_embeddings,
#                 )

#                 # Handle result
#                 if isinstance(result, tuple) and len(result) == 2:
#                     recommendations, similar_services = result
#                 else:
#                     recommendations = result
#                     similar_services = None

#                 # Store in session state
#                 if recommendations is not None and not recommendations.empty:
#                     st.session_state.recommendations = recommendations
#                     st.session_state.similar_services = similar_services
#                     st.session_state.current_page = 1

#                     st.success(f"🎯 Found {len(recommendations)} BSK recommendations!")

#                     # Quick preview
#                     st.markdown("##### 🏆 Top 3 Recommendations")
#                     for i, (_, row) in enumerate(recommendations.head(3).iterrows(), 1):
#                         score_emoji = (
#                             "🟢"
#                             if row["score"] >= 0.7
#                             else "🟡" if row["score"] >= 0.4 else "🔴"
#                         )
#                         st.markdown(
#                             f"**{i}. {score_emoji} {row['bsk_name']}** - Score: `{row['score']:.4f}`"
#                         )
#                         if "reason" in row and pd.notna(row["reason"]):
#                             st.caption(f"💡 {row['reason']}")
#                 else:
#                     st.warning(
#                         "⚠️ No recommendations found. Try different service details or initialize embeddings for better results."
#                     )

#             except Exception as e:
#                 st.error(f"❌ Error generating recommendations: {e}")
#                 with st.expander("Show error details"):
#                     import traceback

#                     st.code(traceback.format_exc())

# # ============================================================================
# # DISPLAY SIMILAR SERVICES
# # ============================================================================

# if submitted and st.session_state.similar_services is not None:
#     st.divider()
#     st.subheader("🔎 Similar Services Found")

#     similar = st.session_state.similar_services

#     if isinstance(similar, pd.DataFrame) and not similar.empty:
#         # Select relevant columns
#         display_cols = []
#         if "service_name" in similar.columns:
#             display_cols.append("service_name")
#         if "service_type" in similar.columns:
#             display_cols.append("service_type")
#         if "total_similarity" in similar.columns:
#             display_cols.append("total_similarity")
#             similar["total_similarity"] = similar["total_similarity"].apply(
#                 lambda x: f"{x:.4f}"
#             )

#         st.dataframe(
#             similar[display_cols].head(5), width='stretch', hide_index=True
#         )
#     else:
#         st.info("No similar services found")

# # ============================================================================
# # DISPLAY RECOMMENDATIONS
# # ============================================================================

# if (
#     st.session_state.recommendations is not None
#     and not st.session_state.recommendations.empty
# ):

#     st.divider()
#     st.subheader("📊 BSK Recommendations")

#     rec = st.session_state.recommendations

#     # Summary Metrics
#     col1, col2, col3, col4 = st.columns(4)

#     with col1:
#         st.metric("Total BSKs", len(rec))

#     with col2:
#         avg_score = rec["score"].mean()
#         st.metric("Avg Score", f"{avg_score:.3f}")

#     with col3:
#         high_score = len(rec[rec["score"] >= 0.7])
#         st.metric("High Score (≥0.7)", high_score)

#     with col4:
#         if "usage_count" in rec.columns:
#             avg_usage = rec["usage_count"].mean()
#             st.metric("Avg Usage", f"{avg_usage:.1f}")

#     # Filters
#     st.markdown("##### 🔍 Filter Results")

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         min_score = st.slider(
#             "Minimum Score",
#             0.0,
#             1.0,
#             0.0,
#             0.05,
#             help="Filter BSKs by minimum recommendation score",
#         )

#     with col2:
#         if "district_name" in rec.columns:
#             districts = ["All"] + sorted(
#                 rec["district_name"].dropna().unique().tolist()
#             )
#             selected_district = st.selectbox("District", districts)
#         else:
#             selected_district = "All"

#     with col3:
#         score_range = st.selectbox(
#             "Score Range", ["All", "High (≥0.7)", "Medium (0.4-0.7)", "Low (<0.4)"]
#         )

#     # Apply filters
#     filtered = rec[rec["score"] >= min_score].copy()

#     if selected_district != "All":
#         filtered = filtered[filtered["district_name"] == selected_district]

#     if score_range != "All":
#         if score_range == "High (≥0.7)":
#             filtered = filtered[filtered["score"] >= 0.7]
#         elif score_range == "Medium (0.4-0.7)":
#             filtered = filtered[(filtered["score"] >= 0.4) & (filtered["score"] < 0.7)]
#         elif score_range == "Low (<0.4)":
#             filtered = filtered[filtered["score"] < 0.4]

#     st.info(f"Showing {len(filtered)} of {len(rec)} BSKs after filtering")

#     # Pagination
#     items_per_page = 25
#     total_pages = max(1, (len(filtered) + items_per_page - 1) // items_per_page)

#     if total_pages > 1:
#         col1, col2, col3 = st.columns([1, 2, 1])

#         with col1:
#             if st.button("◀ Previous", disabled=(st.session_state.current_page <= 1)):
#                 st.session_state.current_page -= 1
#                 st.rerun()

#         with col2:
#             st.markdown(
#                 f"<div style='text-align: center'>Page {st.session_state.current_page} of {total_pages}</div>",
#                 unsafe_allow_html=True,
#             )

#         with col3:
#             if st.button(
#                 "Next ▶", disabled=(st.session_state.current_page >= total_pages)
#             ):
#                 st.session_state.current_page += 1
#                 st.rerun()

#     # Display data
#     if len(filtered) > 0:
#         start_idx = (st.session_state.current_page - 1) * items_per_page
#         end_idx = min(start_idx + items_per_page, len(filtered))

#         display_data = filtered.iloc[start_idx:end_idx]

#         # Select columns
#         base_cols = ["bsk_name", "score"]
#         optional_cols = [
#             "district_name",
#             "block_municipalty_name",
#             "usage_count",
#             "reason",
#         ]
#         display_cols = base_cols + [
#             col for col in optional_cols if col in display_data.columns
#         ]

#         st.dataframe(
#             display_data[display_cols],
#             width='stretch',
#             hide_index=True,
#             column_config={
#                 "score": st.column_config.NumberColumn("Score", format="%.4f"),
#                 "usage_count": st.column_config.NumberColumn(
#                     "Usage Count", format="%d"
#                 ),
#             },
#         )
#     else:
#         st.warning("No BSKs match the current filters")

#     # ========================================================================
#     # MAP VISUALIZATION
#     # ========================================================================

#     if "bsk_lat" in filtered.columns and "bsk_long" in filtered.columns:
#         st.divider()
#         st.subheader("🗺️ Geographic Distribution")

#         col1, col2 = st.columns(2)

#         with col1:
#             use_clustering = st.checkbox(
#                 "Enable clustering",
#                 value=False,
#                 help="Group nearby BSKs for better map performance",
#             )

#         with col2:
#             dot_size = st.slider(
#                 "Marker size",
#                 500,
#                 5000,
#                 2000,
#                 250,
#                 help="Adjust the size of map markers",
#             )

#         # Prepare map data
#         map_df = filtered.copy()
#         map_df = map_df.rename(columns={"bsk_lat": "lat", "bsk_long": "lon"})
#         map_df["lat"] = pd.to_numeric(map_df["lat"], errors="coerce")
#         map_df["lon"] = pd.to_numeric(map_df["lon"], errors="coerce")
#         map_df = map_df.dropna(subset=["lat", "lon"])
#         map_df = map_df[
#             (map_df["lat"].between(-90, 90)) & (map_df["lon"].between(-180, 180))
#         ]

#         # Clustering
#         if use_clustering and len(map_df) > 50:
#             n_clusters = min(50, len(map_df) // 2)
#             kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
#             map_df["cluster"] = kmeans.fit_predict(map_df[["lat", "lon"]].values)

#             cluster_stats = []
#             for cluster_id in range(n_clusters):
#                 cluster_data = map_df[map_df["cluster"] == cluster_id]
#                 if len(cluster_data) > 0:
#                     best_bsk = cluster_data.loc[cluster_data["score"].idxmax()].copy()
#                     best_bsk["cluster_size"] = len(cluster_data)
#                     best_bsk["avg_score"] = cluster_data["score"].mean()
#                     if len(cluster_data) > 1:
#                         best_bsk["bsk_name"] = (
#                             f"{best_bsk['bsk_name']} (+{len(cluster_data)-1} more)"
#                         )
#                     cluster_stats.append(best_bsk)

#             map_df = pd.DataFrame(cluster_stats)
#             st.info(f"Showing {len(map_df)} clusters from {len(filtered)} BSKs")

#         if not map_df.empty:
#             # Prepare for PyDeck
#             map_df["color"] = map_df["score"].apply(get_color_rgba)
#             map_df["score_formatted"] = map_df["score"].apply(lambda x: f"{x:.4f}")

#             # Tooltip
#             if use_clustering and "cluster_size" in map_df.columns:
#                 map_df["avg_score_formatted"] = map_df["avg_score"].apply(
#                     lambda x: f"{x:.4f}"
#                 )
#                 tooltip_html = "<b>{bsk_name}</b><br/>Score: {score_formatted}<br/>Cluster: {cluster_size} BSKs<br/>Avg: {avg_score_formatted}"
#             else:
#                 tooltip_html = "<b>{bsk_name}</b><br/>Score: {score_formatted}"
#                 if "district_name" in map_df.columns:
#                     tooltip_html += "<br/>District: {district_name}"

#             # Create map layer
#             layer = pdk.Layer(
#                 "ScatterplotLayer",
#                 data=map_df,
#                 get_position=["lon", "lat"],
#                 get_color="color",
#                 get_radius=dot_size,
#                 pickable=True,
#                 auto_highlight=True,
#                 radius_scale=1,
#                 radius_min_pixels=3,
#                 radius_max_pixels=50,
#             )

#             # View state
#             view_state = pdk.ViewState(
#                 latitude=map_df["lat"].mean(),
#                 longitude=map_df["lon"].mean(),
#                 zoom=7,
#                 pitch=0,
#             )

#             # Render map
#             st.pydeck_chart(
#                 pdk.Deck(
#                     layers=[layer],
#                     initial_view_state=view_state,
#                     tooltip={"html": tooltip_html, "style": {"color": "white"}},
#                 )
#             )

#             # Legend
#             st.markdown(
#                 """
#             **Legend:** 🟢 High (≥0.7) | 🟡 Medium (0.4-0.7) | 🔴 Low (<0.4)
#             """
#             )
#         else:
#             st.warning("No valid coordinates available for map display")

#     # ========================================================================
#     # ANALYTICS
#     # ========================================================================

#     st.divider()
#     st.subheader("📈 Analytics")

#     tab1, tab2, tab3 = st.tabs(["Score Distribution", "Top BSKs", "District Analysis"])

#     with tab1:
#         # Score histogram
#         score_bins = pd.cut(filtered["score"], bins=10)
#         score_counts = score_bins.value_counts().sort_index()

#         bin_labels = [
#             f"{interval.left:.2f}-{interval.right:.2f}"
#             for interval in score_counts.index
#         ]
#         score_df = pd.DataFrame(
#             {"Score Range": bin_labels, "Count": score_counts.values}
#         )

#         st.bar_chart(score_df.set_index("Score Range")["Count"])

#         # Stats
#         col1, col2, col3 = st.columns(3)
#         with col1:
#             st.metric("Mean", f"{filtered['score'].mean():.4f}")
#         with col2:
#             st.metric("Median", f"{filtered['score'].median():.4f}")
#         with col3:
#             st.metric("Std Dev", f"{filtered['score'].std():.4f}")

#     with tab2:
#         top_20 = filtered.head(20)
#         st.bar_chart(top_20.set_index("bsk_name")["score"], height=500)

#     with tab3:
#         if "district_name" in filtered.columns:
#             district_stats = (
#                 filtered.groupby("district_name")
#                 .agg(
#                     {
#                         "score": ["mean", "count"],
#                         "usage_count": (
#                             "mean" if "usage_count" in filtered.columns else "size"
#                         ),
#                     }
#                 )
#                 .round(3)
#             )
#             district_stats.columns = ["Avg Score", "BSK Count", "Avg Usage"]
#             district_stats = district_stats.sort_values("Avg Score", ascending=False)

#             st.dataframe(district_stats, width='stretch')

#     # ========================================================================
#     # EXPORT
#     # ========================================================================

#     st.divider()
#     st.subheader("💾 Export Results")

#     col1, col2 = st.columns(2)

#     with col1:
#         csv_full = filtered.to_csv(index=False).encode("utf-8")
#         st.download_button(
#             label="📥 Download All Results (CSV)",
#             data=csv_full,
#             file_name="bsk_recommendations_full.csv",
#             mime="text/csv",
#             width='stretch',
#         )

#     with col2:
#         csv_top = filtered.head(50).to_csv(index=False).encode("utf-8")
#         st.download_button(
#             label="📥 Download Top 50 (CSV)",
#             data=csv_top,
#             file_name="bsk_recommendations_top50.csv",
#             mime="text/csv",
#             width='stretch',
#         )

# # ============================================================================
# # FOOTER
# # ============================================================================

# st.divider()
# st.caption(
#     "💡 **Tip:** Initialize embeddings for better semantic understanding of services. Without embeddings, recommendations are based on keyword matching and historical usage patterns."
# )

#######################################################################
# Demo Pipeline for Service Recommendation Page
#######################################################################
"""
Service Recommendation Page - Optimized for Render Free Tier
"""
import streamlit as st
import pandas as pd
import sys
import os
from pathlib import Path
import numpy as np
from sklearn.cluster import KMeans
import pydeck as pdk
import warnings

warnings.filterwarnings("ignore")

# Add project paths
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
sys.path.insert(0, "/opt/render/project/src")

# Set CSV mode
os.environ["DATA_SOURCE"] = "csv"

st.set_page_config(page_title="Service Recommendation", page_icon="🚀", layout="wide")

# ============================================================================
# CHECK IF RUNNING ON RENDER (FREE TIER)
# ============================================================================

IS_RENDER = os.getenv("RENDER", "false").lower() == "true"

if IS_RENDER:
    st.warning(
        """
    ⚠️ **Deployment Note – Demo Mode Enabled (Render Free Tier)**

    This deployed version runs a **lightweight demo recommendation pipeline**.

    🔹 **Original (Production) Pipeline Includes:**
    - Sentence-Transformer–based **semantic embeddings** (`all-MiniLM-L6-v2`)
    - **ChromaDB** persistent vector store for fast similarity search
    - Hybrid similarity scoring:
        • Embedding similarity  
        • TF-IDF cosine similarity  
        • Keyword overlap  
    - Usage-based analytics + geospatial ranking

    🔹 **Why Demo Mode on Render Free Tier?**
    - Render Free Tier provides **very limited RAM**
    - Loading transformer models + vector DB causes **out-of-memory crashes**
    - Persistent embedding initialization is not stable under free-tier constraints

    🔹 **Current Demo Behavior:**
    - Semantic embeddings are **disabled**
    - Recommendations rely on:
        • TF-IDF similarity  
        • Keyword matching  
        • Historical usage patterns  

    ✅ The **full AI-powered pipeline works correctly** in local or higher-memory environments
    and is intentionally reduced here **only for deployment stability**.
    """
    )


# ============================================================================
# LOAD DEPENDENCIES
# ============================================================================


@st.cache_resource
def load_ai_modules():
    """Load AI service modules once"""
    try:
        from ai_service.data_provider import get_all_data
        from ai_service.service_recommendation import (
            recommend_bsk_for_service,
            initialize_service_embeddings,
            get_embedding_stats,
        )

        return {
            "get_all_data": get_all_data,
            "recommend": recommend_bsk_for_service,
            "init_embeddings": initialize_service_embeddings if not IS_RENDER else None,
            "get_stats": get_embedding_stats if not IS_RENDER else None,
            "available": True,
            "error": None,
        }
    except Exception as e:
        return {"available": False, "error": str(e)}


modules = load_ai_modules()

if not modules["available"]:
    st.error(f"❌ Failed to load AI modules: {modules['error']}")
    st.info("Please ensure:")
    st.code(
        """
1. You're running from the project root
2. CSV files are in the data/ directory
3. All dependencies are installed: pip install -r requirements.txt
    """
    )
    st.stop()

# ============================================================================
# LOAD DATA
# ============================================================================


@st.cache_data
def load_csv_data():
    """Load all CSV data with caching"""
    try:
        services_df, bsk_df, deos_df, provisions_df = modules["get_all_data"]()

        if any(df is None or df.empty for df in [services_df, bsk_df, provisions_df]):
            return None, "One or more dataframes is empty or None"

        return {
            "services": services_df,
            "bsks": bsk_df,
            "deos": deos_df,
            "provisions": provisions_df,
        }, None

    except Exception as e:
        return None, str(e)


data, error = load_csv_data()

if data is None:
    st.error(f"❌ Failed to load CSV data: {error}")
    st.info("Check that the following files exist in the data/ directory:")
    st.code(
        """
- service_master.csv
- bsk_master.csv
- deo_master.csv
- provision.csv
    """
    )
    st.stop()

# ============================================================================
# SESSION STATE
# ============================================================================

if "recommendations" not in st.session_state:
    st.session_state.recommendations = None
if "similar_services" not in st.session_state:
    st.session_state.similar_services = None
if "embeddings_ready" not in st.session_state:
    st.session_state.embeddings_ready = False
if "current_page" not in st.session_state:
    st.session_state.current_page = 1

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================


def get_color_rgba(score):
    """Return RGBA color based on score"""
    if score >= 0.7:
        return [46, 204, 113, 220]  # Green
    elif score >= 0.4:
        return [241, 196, 15, 220]  # Yellow
    else:
        return [231, 76, 60, 220]  # Red


# ============================================================================
# MAIN UI
# ============================================================================

st.title("🚀 Service Recommendation System")
st.markdown(
    "Find the best BSK centers for launching new services using AI-powered recommendations"
)
st.divider()

# Status Panel
st.subheader("📊 System Status")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📋 Services", f"{len(data['services']):,}")

with col2:
    st.metric("🏢 BSK Centers", f"{len(data['bsks']):,}")

with col3:
    st.metric("📦 Provisions", f"{len(data['provisions']):,}")

with col4:
    # ✅ FIX: Don't try to load embeddings on Render free tier
    if IS_RENDER:
        st.metric("🧠 Embeddings", "Disabled (Free Tier)")
    else:
        try:
            if modules["get_stats"]:
                stats = modules["get_stats"]()
                embedding_count = stats.get("total_services", 0)
                if embedding_count > 0:
                    st.session_state.embeddings_ready = True
                    st.metric("🧠 Embeddings", f"{embedding_count:,}")
                else:
                    st.metric("🧠 Embeddings", "Not Ready")
            else:
                st.metric("🧠 Embeddings", "Not Available")
        except:
            st.metric("🧠 Embeddings", "Not Ready")

# Embedding initialization section (only show if NOT on Render)
if not IS_RENDER and not st.session_state.embeddings_ready:
    st.info(
        "💡 **Embeddings not initialized.** Embeddings improve recommendation quality by understanding semantic meaning."
    )

    col1, col2 = st.columns([3, 1])
    with col1:
        st.write(
            "Without embeddings, recommendations are based on keyword matching and usage patterns only."
        )
    with col2:
        if st.button(
            "🔄 Initialize Embeddings", type="secondary", use_container_width=True
        ):
            with st.spinner("Initializing embeddings... This may take 1-2 minutes."):
                try:
                    if modules["init_embeddings"]:
                        modules["init_embeddings"](data["services"], force_rebuild=True)
                        st.session_state.embeddings_ready = True
                        st.success("✅ Embeddings initialized successfully!")
                        st.rerun()
                except Exception as e:
                    st.error(f"❌ Failed to initialize embeddings: {e}")

st.divider()

# ============================================================================
# INPUT FORM
# ============================================================================

st.subheader("🔎 New Service Details")

with st.form("service_input_form"):
    col1, col2 = st.columns([2, 1])

    with col1:
        service_name = st.text_input(
            "Service Name *",
            placeholder="e.g., Digital Ration Card Application",
            help="Enter the name of the new government service",
        )

    with col2:
        service_type = st.text_input(
            "Service Type",
            value="Government Service",
            placeholder="e.g., Certification, Application",
            help="Optional: Category or type of service",
        )

    service_desc = st.text_area(
        "Service Description *",
        placeholder="Provide a detailed description of the service, including who it's for, what documents are needed, and any other relevant information...",
        height=120,
        help="More detailed descriptions lead to better recommendations",
    )

    st.markdown("##### ⚙️ Recommendation Options")

    col1, col2, col3 = st.columns(3)

    with col1:
        # ✅ FIX: Disable embeddings on Render, force disabled
        use_embeddings = st.checkbox(
            "Use semantic embeddings",
            value=False if IS_RENDER else st.session_state.embeddings_ready,
            disabled=True if IS_RENDER else not st.session_state.embeddings_ready,
            help=(
                "Disabled on free tier due to memory constraints"
                if IS_RENDER
                else "Better quality recommendations using AI understanding (requires initialization)"
            ),
        )

    with col2:
        top_n = st.number_input(
            "Number of recommendations",
            min_value=5,
            max_value=500,
            value=100,
            step=5,
            help="How many BSKs to recommend",
        )

    with col3:
        st.write("")  # Spacing
        st.write("")  # Spacing

    submitted = st.form_submit_button(
        "🎯 Get Recommendations", type="primary", use_container_width=True
    )

# ============================================================================
# PROCESS FORM SUBMISSION
# ============================================================================

if submitted:
    # Validation
    if not service_name.strip() or not service_desc.strip():
        st.error("❌ Please provide both service name and description")
    else:
        with st.spinner("🤖 Analyzing services and generating recommendations..."):
            try:
                # Prepare input
                new_service = {
                    "service_name": service_name.strip(),
                    "service_type": service_type.strip(),
                    "service_desc": service_desc.strip(),
                }

                # ✅ FIX: Force embeddings OFF on Render
                use_embeddings_final = False if IS_RENDER else use_embeddings

                # Generate recommendations
                result = modules["recommend"](
                    new_service=new_service,
                    services_df=data["services"],
                    provisions_df=data["provisions"],
                    bsk_df=data["bsks"],
                    top_n=top_n,
                    target_location=None,
                    use_precomputed_embeddings=use_embeddings_final,
                )

                # Handle result
                if isinstance(result, tuple) and len(result) == 2:
                    recommendations, similar_services = result
                else:
                    recommendations = result
                    similar_services = None

                # Store in session state
                if recommendations is not None and not recommendations.empty:
                    st.session_state.recommendations = recommendations
                    st.session_state.similar_services = similar_services
                    st.session_state.current_page = 1

                    st.success(f"🎯 Found {len(recommendations)} BSK recommendations!")

                    # Quick preview
                    st.markdown("##### 🏆 Top 3 Recommendations")
                    for i, (_, row) in enumerate(recommendations.head(3).iterrows(), 1):
                        score_emoji = (
                            "🟢"
                            if row["score"] >= 0.7
                            else "🟡" if row["score"] >= 0.4 else "🔴"
                        )
                        st.markdown(
                            f"**{i}. {score_emoji} {row['bsk_name']}** - Score: `{row['score']:.4f}`"
                        )
                        if "reason" in row and pd.notna(row["reason"]):
                            st.caption(f"💡 {row['reason']}")
                else:
                    st.warning(
                        "⚠️ No recommendations found. Try different service details or initialize embeddings for better results."
                    )

            except Exception as e:
                st.error(f"❌ Error generating recommendations: {e}")
                with st.expander("Show error details"):
                    import traceback

                    st.code(traceback.format_exc())

# ============================================================================
# DISPLAY SIMILAR SERVICES
# ============================================================================

if submitted and st.session_state.similar_services is not None:
    st.divider()
    st.subheader("🔎 Similar Services Found")

    similar = st.session_state.similar_services

    if isinstance(similar, pd.DataFrame) and not similar.empty:
        display_cols = []
        if "service_name" in similar.columns:
            display_cols.append("service_name")
        if "service_type" in similar.columns:
            display_cols.append("service_type")
        if "total_similarity" in similar.columns:
            display_cols.append("total_similarity")
            similar["total_similarity"] = similar["total_similarity"].apply(
                lambda x: f"{x:.4f}"
            )

        st.dataframe(
            similar[display_cols].head(5), use_container_width=True, hide_index=True
        )
    else:
        st.info("No similar services found")

# ============================================================================
# DISPLAY RECOMMENDATIONS (REST OF YOUR CODE STAYS THE SAME)
# ============================================================================

if (
    st.session_state.recommendations is not None
    and not st.session_state.recommendations.empty
):

    st.divider()
    st.subheader("📊 BSK Recommendations")

    rec = st.session_state.recommendations

    # Summary Metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total BSKs", len(rec))

    with col2:
        avg_score = rec["score"].mean()
        st.metric("Avg Score", f"{avg_score:.3f}")

    with col3:
        high_score = len(rec[rec["score"] >= 0.7])
        st.metric("High Score (≥0.7)", high_score)

    with col4:
        if "usage_count" in rec.columns:
            avg_usage = rec["usage_count"].mean()
            st.metric("Avg Usage", f"{avg_usage:.1f}")

    # Filters
    st.markdown("##### 🔍 Filter Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        min_score = st.slider(
            "Minimum Score",
            0.0,
            1.0,
            0.0,
            0.05,
            help="Filter BSKs by minimum recommendation score",
        )

    with col2:
        if "district_name" in rec.columns:
            districts = ["All"] + sorted(
                rec["district_name"].dropna().unique().tolist()
            )
            selected_district = st.selectbox("District", districts)
        else:
            selected_district = "All"

    with col3:
        score_range = st.selectbox(
            "Score Range", ["All", "High (≥0.7)", "Medium (0.4-0.7)", "Low (<0.4)"]
        )

    # Apply filters
    filtered = rec[rec["score"] >= min_score].copy()

    if selected_district != "All":
        filtered = filtered[filtered["district_name"] == selected_district]

    if score_range != "All":
        if score_range == "High (≥0.7)":
            filtered = filtered[filtered["score"] >= 0.7]
        elif score_range == "Medium (0.4-0.7)":
            filtered = filtered[(filtered["score"] >= 0.4) & (filtered["score"] < 0.7)]
        elif score_range == "Low (<0.4)":
            filtered = filtered[filtered["score"] < 0.4]

    st.info(f"Showing {len(filtered)} of {len(rec)} BSKs after filtering")

    # Pagination
    items_per_page = 25
    total_pages = max(1, (len(filtered) + items_per_page - 1) // items_per_page)

    if total_pages > 1:
        col1, col2, col3 = st.columns([1, 2, 1])

        with col1:
            if st.button("◀ Previous", disabled=(st.session_state.current_page <= 1)):
                st.session_state.current_page -= 1
                st.rerun()

        with col2:
            st.markdown(
                f"<div style='text-align: center'>Page {st.session_state.current_page} of {total_pages}</div>",
                unsafe_allow_html=True,
            )

        with col3:
            if st.button(
                "Next ▶", disabled=(st.session_state.current_page >= total_pages)
            ):
                st.session_state.current_page += 1
                st.rerun()

    # Display data
    if len(filtered) > 0:
        start_idx = (st.session_state.current_page - 1) * items_per_page
        end_idx = min(start_idx + items_per_page, len(filtered))

        display_data = filtered.iloc[start_idx:end_idx]

        # Select columns
        base_cols = ["bsk_name", "score"]
        optional_cols = [
            "district_name",
            "block_municipalty_name",
            "usage_count",
            "reason",
        ]
        display_cols = base_cols + [
            col for col in optional_cols if col in display_data.columns
        ]

        st.dataframe(
            display_data[display_cols],
            use_container_width=True,
            hide_index=True,
            column_config={
                "score": st.column_config.NumberColumn("Score", format="%.4f"),
                "usage_count": st.column_config.NumberColumn(
                    "Usage Count", format="%d"
                ),
            },
        )
    else:
        st.warning("No BSKs match the current filters")

    # Map and Analytics sections continue exactly as before...
    # (Include all your existing map visualization and analytics code here)
    # ========================================================================
    # MAP VISUALIZATION
    # ========================================================================

    if "bsk_lat" in filtered.columns and "bsk_long" in filtered.columns:
        st.divider()
        st.subheader("🗺️ Geographic Distribution")

        col1, col2 = st.columns(2)

        with col1:
            use_clustering = st.checkbox(
                "Enable clustering",
                value=False,
                help="Group nearby BSKs for better map performance",
            )

        with col2:
            dot_size = st.slider(
                "Marker size",
                500,
                5000,
                2000,
                250,
                help="Adjust the size of map markers",
            )

        # Prepare map data
        map_df = filtered.copy()
        map_df = map_df.rename(columns={"bsk_lat": "lat", "bsk_long": "lon"})
        map_df["lat"] = pd.to_numeric(map_df["lat"], errors="coerce")
        map_df["lon"] = pd.to_numeric(map_df["lon"], errors="coerce")
        map_df = map_df.dropna(subset=["lat", "lon"])
        map_df = map_df[
            (map_df["lat"].between(-90, 90)) & (map_df["lon"].between(-180, 180))
        ]

        # Clustering
        if use_clustering and len(map_df) > 50:
            n_clusters = min(50, len(map_df) // 2)
            kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
            map_df["cluster"] = kmeans.fit_predict(map_df[["lat", "lon"]].values)

            cluster_stats = []
            for cluster_id in range(n_clusters):
                cluster_data = map_df[map_df["cluster"] == cluster_id]
                if len(cluster_data) > 0:
                    best_bsk = cluster_data.loc[cluster_data["score"].idxmax()].copy()
                    best_bsk["cluster_size"] = len(cluster_data)
                    best_bsk["avg_score"] = cluster_data["score"].mean()
                    if len(cluster_data) > 1:
                        best_bsk["bsk_name"] = (
                            f"{best_bsk['bsk_name']} (+{len(cluster_data)-1} more)"
                        )
                    cluster_stats.append(best_bsk)

            map_df = pd.DataFrame(cluster_stats)
            st.info(f"Showing {len(map_df)} clusters from {len(filtered)} BSKs")

        if not map_df.empty:
            # Prepare for PyDeck
            map_df["color"] = map_df["score"].apply(get_color_rgba)
            map_df["score_formatted"] = map_df["score"].apply(lambda x: f"{x:.4f}")

            # Tooltip
            if use_clustering and "cluster_size" in map_df.columns:
                map_df["avg_score_formatted"] = map_df["avg_score"].apply(
                    lambda x: f"{x:.4f}"
                )
                tooltip_html = "<b>{bsk_name}</b><br/>Score: {score_formatted}<br/>Cluster: {cluster_size} BSKs<br/>Avg: {avg_score_formatted}"
            else:
                tooltip_html = "<b>{bsk_name}</b><br/>Score: {score_formatted}"
                if "district_name" in map_df.columns:
                    tooltip_html += "<br/>District: {district_name}"

            # Create map layer
            layer = pdk.Layer(
                "ScatterplotLayer",
                data=map_df,
                get_position=["lon", "lat"],
                get_color="color",
                get_radius=dot_size,
                pickable=True,
                auto_highlight=True,
                radius_scale=1,
                radius_min_pixels=3,
                radius_max_pixels=50,
            )

            # View state
            view_state = pdk.ViewState(
                latitude=map_df["lat"].mean(),
                longitude=map_df["lon"].mean(),
                zoom=7,
                pitch=0,
            )

            # Render map
            st.pydeck_chart(
                pdk.Deck(
                    layers=[layer],
                    initial_view_state=view_state,
                    tooltip={"html": tooltip_html, "style": {"color": "white"}},
                )
            )

            # Legend
            st.markdown(
                """
            **Legend:** 🟢 High (≥0.7) | 🟡 Medium (0.4-0.7) | 🔴 Low (<0.4)
            """
            )
        else:
            st.warning("No valid coordinates available for map display")

    # Export section
    st.divider()
    st.subheader("💾 Export Results")

    col1, col2 = st.columns(2)

    with col1:
        csv_full = filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download All Results (CSV)",
            data=csv_full,
            file_name="bsk_recommendations_full.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with col2:
        csv_top = filtered.head(50).to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Top 50 (CSV)",
            data=csv_top,
            file_name="bsk_recommendations_top50.csv",
            mime="text/csv",
            use_container_width=True,
        )
    st.divider()
    st.subheader("📈 Analytics")

    tab1, tab2, tab3 = st.tabs(["Score Distribution", "Top BSKs", "District Analysis"])

    with tab1:
        # Score histogram
        score_bins = pd.cut(filtered["score"], bins=10)
        score_counts = score_bins.value_counts().sort_index()

        bin_labels = [
            f"{interval.left:.2f}-{interval.right:.2f}"
            for interval in score_counts.index
        ]
        score_df = pd.DataFrame(
            {"Score Range": bin_labels, "Count": score_counts.values}
        )

        st.bar_chart(score_df.set_index("Score Range")["Count"])

        # Stats
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Mean", f"{filtered['score'].mean():.4f}")
        with col2:
            st.metric("Median", f"{filtered['score'].median():.4f}")
        with col3:
            st.metric("Std Dev", f"{filtered['score'].std():.4f}")

    with tab2:
        top_20 = filtered.head(20)
        st.bar_chart(top_20.set_index("bsk_name")["score"], height=500)

    with tab3:
        if "district_name" in filtered.columns:
            district_stats = (
                filtered.groupby("district_name")
                .agg(
                    {
                        "score": ["mean", "count"],
                        "usage_count": (
                            "mean" if "usage_count" in filtered.columns else "size"
                        ),
                    }
                )
                .round(3)
            )
            district_stats.columns = ["Avg Score", "BSK Count", "Avg Usage"]
            district_stats = district_stats.sort_values("Avg Score", ascending=False)

            st.dataframe(district_stats, width="stretch")

# Footer
st.divider()
if IS_RENDER:
    st.caption(
        "ℹ️ **Note:** Running on Render Free Tier with embeddings disabled. "
        "Recommendations are based on keyword matching and historical usage patterns."
    )
else:
    st.caption(
        "💡 **Tip:** Initialize embeddings for better semantic understanding of services. "
        "Without embeddings, recommendations are based on keyword matching and historical usage patterns."
    )

import streamlit.components.v1 as components
import streamlit as st
from supabase import create_client
import os

# Supabase credentials
SUPABASE_URL = "https://hvqqidkeolwavvdtmebg.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imh2cXFpZGtlb2x3YXZ2ZHRtZWJnIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc2MTI4NDgxMSwiZXhwIjoyMDc2ODYwODExfQ.VGkhLFHTVm3q5UQT62Migpzy1pEhlWagkAZsFhVflYY"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.set_page_config(page_title="Inventory Dashboard", layout="wide")

tab1, tab2 = st.tabs(["🔧 Admin Panel", "🌐 Realtime Viewer"])

# 🔧 Admin Panel
with tab1:
    st.title("🛒 Inventory Dashboard")

    # Add product form
    with st.form("add_product"):
        name = st.text_input("Product Name")
        price = st.number_input("Price", min_value=0.0)
        quantity = st.number_input("Quantity", min_value=0)
        submitted = st.form_submit_button("Add Product")
        if submitted:
            user_id = "a3f1c8e2-4b6d-4e9a-9d3e-2a8c9f6b7e1f"
            product = supabase.table("products").insert({
                "user_id": user_id,
                "name": name,
                "price": price,
                "quantity": quantity
            }).execute().data[0]

            # Log the insert
            supabase.table("audit_logs").insert({
                "table_name": "products",
                "record_id": product["id"],
                "operation": "INSERT",
                "changed_by": user_id
            }).execute()

            st.success("✅ Product added!")
            st.rerun()

    # Display products
    products = supabase.table("products").select("*").execute().data

    # 📊 DB Status
    st.caption(f"Total Products: {len(products)}")
    last_updated = max([p["created_at"] for p in products]) if products else "N/A"
    st.caption(f"Last Updated: {last_updated}")

    st.subheader("📦 Product List")
    for p in products:
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.write(f"**{p['name']}** — ₹{round(p['price']):,} ({p['quantity']} units)")
        with col2:
            if st.button("✏️ Edit", key=f"edit_{p['id']}"):
                st.session_state.edit_product = p
        with col3:
            if st.button("🗑️ Delete", key=f"delete_{p['id']}"):
                supabase.table("products").delete().eq("id", p["id"]).execute()

                # Log the delete
                supabase.table("audit_logs").insert({
                    "table_name": "products",
                    "record_id": p["id"],
                    "operation": "DELETE",
                    "changed_by": "a3f1c8e2-4b6d-4e9a-9d3e-2a8c9f6b7e1f"
                }).execute()

                st.success(f"🗑️ Deleted {p['name']}")
                st.rerun()

    # Edit product form
    if "edit_product" in st.session_state:
        p = st.session_state.edit_product
        st.subheader(f"✏️ Edit Product: {p['name']}")
        with st.form("edit_product_form"):
            new_name = st.text_input("Product Name", value=p["name"])
            new_price = st.number_input("Price", value=p["price"], min_value=0.0)
            new_quantity = st.number_input("Quantity", value=p["quantity"], min_value=0)
            update = st.form_submit_button("Update Product")
            if update:
                supabase.table("products").update({
                    "name": new_name,
                    "price": new_price,
                    "quantity": new_quantity
                }).eq("id", p["id"]).execute()

                # Log the update
                supabase.table("audit_logs").insert({
                    "table_name": "products",
                    "record_id": p["id"],
                    "operation": "UPDATE",
                    "changed_by": "a3f1c8e2-4b6d-4e9a-9d3e-2a8c9f6b7e1f"
                }).execute()

                st.success("✅ Product updated!")
                del st.session_state.edit_product
                st.rerun()

    # 📝 Recent Audit Logs
    st.subheader("📝 Recent Audit Logs")
    logs = supabase.table("audit_logs").select("*").order("created_at", desc=True).limit(5).execute().data
    for log in logs:
        st.write(f"{log['operation']} on {log['table_name']} → {log['record_id']} by {log['changed_by']} at {log['created_at']}")

# 🌐 Realtime Viewer
with tab2:
    st.subheader("🌐 Realtime Inventory Viewer")
    html_path = os.path.join("frontend", "index.html")
    with open(html_path, "r", encoding="utf-8") as f:
        html_code = f.read()
    components.html(html_code, height=900, scrolling=True)
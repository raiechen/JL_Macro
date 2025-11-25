import streamlit as st
import pandas as pd
from io import BytesIO
from datetime import datetime

st.set_page_config(page_title="Excel Data Mapper", page_icon="📊", layout="wide")

st.title("📊 Excel Data Mapper")
st.write("Upload your raw data Excel file to map columns to the DB template format")

# Column mapping configuration
COLUMN_MAPPING = {
    'Orders': 'ProjectNumber',
    'Project name': 'ProjectName',
    'Project manager': 'ProcessedBy',
    'T- Document Type': 'DocumentType',
    'T - Document Description': 'DocumentDescription',
    'T- If Other, Please Specify:': 'OtherDocumentType',
    'T/I- Type of Service': 'TRServiceDetailed',
    'T/I - Member Request Date': 'MemberRequestDate',
    'Start date/ time': 'ClientDateApproved',
    'Due date/ end date': 'ClientDueDate',
    'Line of Business': 'LineOfBusiness',
    'Payor Department': 'PayorDepartment',
    'T- Mandated by DMHC, CMS, or NCQA': 'Mandated'
}

# Define all template columns in the correct order
TEMPLATE_COLUMNS = [
    'ProcessedBy', 'ProjectNumber', 'ProjectName', 'TRServiceDetailed', 'Mandated',
    'DocumentType', 'DocumentDescription', 'OtherDocumentType', 
    'NumberOfDocumentsPerLanguage', 'NumberOfWords', 'NumberOfHours',
    'SourceLanguage', 'TargetLanguage', 'Other Language',
    'MemberRequestDate', 'ClientDateApproved', 'VendorDueDate', 
    'VendorDateDelivered', 'ClientDueDate', 'ClientDateDelivered',
    'ClientDueDateModified', 'ReasonClientDueDateModified',
    'Delivered(TEP,Edit,Proof,DTP)NumberOfDoc', 'AudioNumberOfDocDelivered',
    'LargePrintNumberOfDocDelivered', 'BrailleNumberOfDocDelivered',
    'MailingDate', 'RushJob', 'RushReason', 'PayorDepartment',
    'LineOfBusiness', 'VendorName', 'PONumber', 'ProjectTotal'
]

def process_excel_file(uploaded_file):
    """Process the uploaded Excel file and map columns to template format"""
    try:
        # Read the raw data from 'Orders' sheet
        df_raw = pd.read_excel(uploaded_file, sheet_name='Orders')
        
        # Create empty DataFrame with template columns
        df_mapped = pd.DataFrame(columns=TEMPLATE_COLUMNS)
        
        # Map columns from raw data to template
        for raw_col, template_col in COLUMN_MAPPING.items():
            if raw_col in df_raw.columns:
                df_mapped[template_col] = df_raw[raw_col]
            else:
                st.warning(f"Column '{raw_col}' not found in raw data")
        
        return df_mapped, df_raw
    
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")
        return None, None

def convert_df_to_excel(df):
    """Convert DataFrame to Excel file in memory with auto-adjusted column widths"""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='Sheet1')

        # Get the xlsxwriter worksheet object
        worksheet = writer.sheets['Sheet1']

        # Auto-adjust column widths based on content
        for idx, col in enumerate(df.columns):
            # Calculate the maximum length needed for this column
            # Check both the column name and the data in the column
            max_length = len(str(col))  # Start with column name length

            # Check the content length (convert to string and get max length)
            if len(df[col]) > 0:
                max_content_length = df[col].astype(str).map(len).max()
                max_length = max(max_length, max_content_length)

            # Set a reasonable maximum width (50 characters) and minimum (10 characters)
            adjusted_width = min(max(max_length + 2, 10), 50)

            # Set the column width
            worksheet.set_column(idx, idx, adjusted_width)

    output.seek(0)
    return output

# File upload section
st.subheader("📁 Upload Raw Data File")
uploaded_file = st.file_uploader("Choose your raw data Excel file", type=['xlsx', 'xls'])

if uploaded_file is not None:
    with st.spinner("Processing file..."):
        df_mapped, df_raw = process_excel_file(uploaded_file)
    
    if df_mapped is not None and df_raw is not None:
        st.success(f"✅ Successfully processed {len(df_mapped)} rows!")
        
        # Display column mapping info
        with st.expander("📋 Column Mapping Details", expanded=False):
            st.write("**Mapped Columns:**")
            mapping_df = pd.DataFrame([
                {"Raw Data Column": k, "Template Column": v} 
                for k, v in COLUMN_MAPPING.items()
            ])
            st.dataframe(mapping_df, use_container_width=True)
        
        # Display data preview
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📄 Raw Data Preview")
            st.dataframe(df_raw.head(10), use_container_width=True)
            st.caption(f"Total rows: {len(df_raw)}, Total columns: {len(df_raw.columns)}")
        
        with col2:
            st.subheader("📄 Mapped Data Preview")
            st.dataframe(df_mapped.head(10), use_container_width=True)
            st.caption(f"Total rows: {len(df_mapped)}, Total columns: {len(df_mapped.columns)}")
        
        # Download section
        st.subheader("💾 Download Processed File")
        
        excel_file = convert_df_to_excel(df_mapped)
        
        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"00_DB Template_{timestamp}.xlsx"
        
        st.download_button(
            label="📥 Download 00_DB Template.xlsx",
            data=excel_file,
            file_name=output_filename,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
        
        # Statistics
        st.subheader("📊 Processing Statistics")
        stats_col1, stats_col2, stats_col3 = st.columns(3)
        
        with stats_col1:
            st.metric("Total Records", len(df_mapped))
        
        with stats_col2:
            st.metric("Mapped Columns", len(COLUMN_MAPPING))
        
        with stats_col3:
            non_empty_cols = df_mapped.count().sum()
            st.metric("Non-Empty Values", non_empty_cols)

else:
    st.info("👆 Please upload an Excel file to begin processing")
    
    # Show expected format
    with st.expander("ℹ️ Expected File Format"):
        st.write("""
        **Requirements:**
        - File format: Excel (.xlsx or .xls)
        - Sheet name: 'Orders'
        - Required columns:
        """)
        for col in COLUMN_MAPPING.keys():
            st.write(f"  - {col}")

# Footer
st.divider()
st.caption("Built with Streamlit • Excel Data Mapper v1.0")

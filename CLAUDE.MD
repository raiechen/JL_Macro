# JL_Macro Project - Claude Context

## Project Overview

JL_Macro is a Streamlit web application that automates the mapping of columns from raw Excel data files to a standardized database template format. The application is designed to streamline data transformation for project management and tracking purposes.

**Primary Purpose**: Transform incoming project data from various sources into a consistent 34-column database template format.

## Architecture

### Technology Stack
- **Framework**: Streamlit (web UI framework)
- **Data Processing**: Pandas (DataFrame manipulation)
- **Excel I/O**: openpyxl (reading), xlsxwriter (writing with formatting)
- **Python Version**: 3.8+

### Project Structure
```
JL_Macro/
├── app.py              # Main Streamlit application (single-file architecture)
├── requirements.txt    # Python dependencies
├── README.md          # User-facing documentation
└── CLAUDE.MD          # This file - AI assistant context
```

## Core Components

### 1. Column Mapping Configuration (app.py:12-26)

The `COLUMN_MAPPING` dictionary defines the transformation rules:
```python
{
    'Orders': 'ProjectNumber',
    'Project name': 'ProjectName',
    # ... 11 more mappings
}
```

**Important Notes**:
- Raw column names include special characters and spaces (exact match required)
- Only 13 out of 34 template columns are populated from raw data
- Remaining 21 columns are left empty for manual data entry or future processing

### 2. Template Columns (app.py:29-41)

The `TEMPLATE_COLUMNS` list defines the exact order of the 34 standardized output columns. These cover:
- Project identification (ProcessedBy, ProjectNumber, ProjectName)
- Service details (TRServiceDetailed, DocumentType, Mandated)
- Document metrics (NumberOfDocumentsPerLanguage, NumberOfWords, NumberOfHours)
- Language tracking (SourceLanguage, TargetLanguage)
- Date tracking (6 different date fields)
- Vendor information (VendorName, PONumber, ProjectTotal)

### 3. Core Functions

#### `process_excel_file(uploaded_file)` (app.py:43-63)
- Reads 'Orders' sheet from uploaded Excel file
- Creates empty DataFrame with template columns
- Maps columns according to COLUMN_MAPPING
- Returns both mapped and raw DataFrames for preview
- Displays warnings for missing columns

#### `convert_df_to_excel(df)` (app.py:65-92)
- Converts DataFrame to Excel in-memory (BytesIO)
- Auto-adjusts column widths based on content
- Width range: 10-50 characters
- Uses xlsxwriter engine for formatting control

## Code Patterns & Conventions

### Data Flow
1. User uploads Excel file via Streamlit file_uploader
2. File processed through `process_excel_file()`
3. Preview displayed in two-column layout (raw vs mapped)
4. User downloads processed file via `convert_df_to_excel()`
5. Output filename includes timestamp: `00_DB Template_YYYYMMDD_HHMMSS.xlsx`

### UI Layout
- Wide layout mode (page_config)
- Two-column preview section (col1, col2)
- Expandable sections for mapping details and expected format
- Three-column statistics display
- Download button with auto-generated filename

### Error Handling
- Try-except in `process_excel_file()` catches general errors
- User-facing error messages via `st.error()`
- Warnings for missing columns via `st.warning()`
- Validation messages via `st.success()` and `st.info()`

## Important Context

### Data Assumptions
1. **Input Requirements**:
   - File must have sheet named 'Orders' (case-sensitive)
   - Column names must match exactly (including spaces and special characters)
   - Supported formats: .xlsx, .xls

2. **Missing Data Handling**:
   - Missing raw columns trigger warnings but don't stop processing
   - Unmapped template columns remain empty (NaN)
   - All 34 template columns present in output regardless of input

3. **Column Width Logic**:
   - Calculated from max(column_name_length, content_length)
   - Minimum width: 10 characters
   - Maximum width: 50 characters
   - 2-character padding added

### Known Patterns
- Single-sheet input ('Orders')
- Single-sheet output ('Sheet1')
- No data validation or transformation beyond column mapping
- No date parsing or formatting
- No data type enforcement

## Development Guidelines

### When Modifying Column Mappings
1. Update `COLUMN_MAPPING` dictionary
2. Ensure new template columns are added to `TEMPLATE_COLUMNS` in desired order
3. Update README.md column mapping table
4. Update expected format section in the UI (app.py:162-170)

### When Adding Features
- Maintain single-file architecture for simplicity
- Use Streamlit's expander widgets for collapsible sections
- Follow existing error handling pattern (st.error/warning/success)
- Keep preview limited to 10 rows for performance
- Test with files missing expected columns

### When Changing Excel Output
- Modify `convert_df_to_excel()` function
- Be aware: xlsxwriter cannot modify existing files, only create new ones
- Column width changes should respect the 10-50 character range
- Remember to seek(0) on BytesIO before returning

## Common Tasks

### Adding a New Column Mapping
```python
# 1. Add to COLUMN_MAPPING
COLUMN_MAPPING['Raw Column Name'] = 'TemplateName'

# 2. Add to TEMPLATE_COLUMNS (if new template column)
TEMPLATE_COLUMNS = [..., 'TemplateName', ...]

# 3. Update documentation
```

### Changing Input Sheet Name
```python
# In process_excel_file()
df_raw = pd.read_excel(uploaded_file, sheet_name='NewSheetName')
```

### Modifying Output Filename Pattern
```python
# In download section (app.py:133-134)
output_filename = f"CustomPrefix_{timestamp}.xlsx"
```

## Dependencies

Critical dependencies (from requirements.txt):
- streamlit>=1.28.0 - Web framework
- pandas>=2.0.0 - Data manipulation
- openpyxl>=3.1.0 - Excel reading
- xlsxwriter>=3.1.0 - Excel writing with formatting

## Testing Considerations

When testing changes:
1. Test with file containing all expected columns
2. Test with file missing some columns (should show warnings)
3. Test with file missing 'Orders' sheet (should error)
4. Verify column width adjustment works with long/short content
5. Check timestamp format in downloaded filename
6. Verify all 34 template columns present in output

## Recent Changes

- Fixed Excel column width to properly display full column names (PR #2)
- Added comprehensive README.md documentation (PR #1)
- Initial implementation with column mapping and auto-width feature

## Git Workflow

- Main development happens on feature branches prefixed with `claude/`
- Branch naming pattern: `claude/<description>-<session-id>`
- Always push to feature branch, never directly to main
- Current branch: `claude/update-claude-md-015NVe1eTPyLz2CdY2cK4Vxe`

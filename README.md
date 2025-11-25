# JL_Macro - Excel Data Mapper

A Streamlit web application that automatically maps columns from raw Excel data to a standardized database template format. This tool streamlines the process of transforming project data into a consistent format for database import.

## Features

- **Automated Column Mapping**: Intelligently maps raw data columns to standardized template columns
- **Real-time Preview**: View both raw and mapped data side-by-side before downloading
- **Data Validation**: Warnings for missing columns in the source data
- **Statistics Dashboard**: See processing metrics including total records, mapped columns, and non-empty values
- **Excel Export**: Download processed data in Excel format with timestamped filenames
- **User-friendly Interface**: Clean, intuitive web interface built with Streamlit

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd JL_Macro
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Streamlit application:
```bash
streamlit run app.py
```

2. Open your web browser and navigate to the URL shown in the terminal (typically `http://localhost:8501`)

3. Upload your raw data Excel file:
   - File must be in Excel format (.xlsx or .xls)
   - File must contain a sheet named 'Orders'
   - File should include the expected columns (see below)

4. Review the mapped data preview and statistics

5. Download the processed file using the download button

## Expected Input Format

Your Excel file should contain a sheet named **'Orders'** with the following columns:

- Orders
- Project name
- Project manager
- T- Document Type
- T - Document Description
- T- If Other, Please Specify:
- T/I- Type of Service
- T/I - Member Request Date
- Start date/ time
- Due date/ end date
- Line of Business
- Payor Department
- T- Mandated by DMHC, CMS, or NCQA

## Column Mapping

The application maps raw data columns to the following template columns:

| Raw Data Column | Template Column |
|----------------|-----------------|
| Orders | ProjectNumber |
| Project name | ProjectName |
| Project manager | ProcessedBy |
| T- Document Type | DocumentType |
| T - Document Description | DocumentDescription |
| T- If Other, Please Specify: | OtherDocumentType |
| T/I- Type of Service | TRServiceDetailed |
| T/I - Member Request Date | MemberRequestDate |
| Start date/ time | ClientDateApproved |
| Due date/ end date | ClientDueDate |
| Line of Business | LineOfBusiness |
| Payor Department | PayorDepartment |
| T- Mandated by DMHC, CMS, or NCQA | Mandated |

## Output Format

The application generates an Excel file with 34 standardized template columns including:

- Project information (ProcessedBy, ProjectNumber, ProjectName)
- Service details (TRServiceDetailed, DocumentType, Mandated)
- Document metrics (NumberOfDocumentsPerLanguage, NumberOfWords, NumberOfHours)
- Language information (SourceLanguage, TargetLanguage)
- Date tracking (MemberRequestDate, ClientDateApproved, ClientDueDate, etc.)
- Vendor information (VendorName, PONumber, ProjectTotal)
- And more...

## Output File

Downloaded files are automatically named with a timestamp:
```
00_DB Template_YYYYMMDD_HHMMSS.xlsx
```

## Dependencies

- **streamlit** (>=1.28.0): Web application framework
- **pandas** (>=2.0.0): Data manipulation and analysis
- **openpyxl** (>=3.1.0): Excel file reading support
- **xlsxwriter** (>=3.1.0): Excel file writing support

## Project Structure

```
JL_Macro/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## Troubleshooting

**Issue**: Column not found warning
- **Solution**: Ensure your Excel file contains all expected columns with exact naming (including special characters and spaces)

**Issue**: Error processing file
- **Solution**: Verify that your Excel file contains a sheet named 'Orders' and is not corrupted

**Issue**: Application won't start
- **Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is provided as-is for internal use.

## Support

For questions or issues, please contact the project maintainer or open an issue in the repository.

---

**Version**: 1.0
**Built with**: Streamlit

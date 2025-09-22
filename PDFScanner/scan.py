import tabula


def scan_pdf(pdf_path=r"PathHere"):
    # Extract all tables from all pages
    tables = tabula.read_pdf(pdf_path, pages='all', multiple_tables=True)

    df = tables[0]

    # Rename columns if needed
    df.columns = ["S.No", "StationNo", "ShiftTime", "MasterName"]

    # Remove any empty rows
    df = df.dropna(how="all")

    # Set StationNo as index for easy lookup
    df.set_index("StationNo", inplace=True)

    return df

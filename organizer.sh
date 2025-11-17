#!/bin/bash

ARCHIVE_DIR="archive"
LOG_FILE="organizer.log"


log_message() {
    local message="$1"
    echo -e "[$(date '+%Y-%m-%d %H:%M:%S')] $message"
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $message" >> "$LOG_FILE"
}


log_separator() {
    echo "========================================" >> "$LOG_FILE"
}


if [ ! -d "$ARCHIVE_DIR" ]; then
    mkdir "$ARCHIVE_DIR"
    log_message "Created archive directory: $ARCHIVE_DIR"
else
    log_message "Archive directory already exists: $ARCHIVE_DIR"
fi

# Step 2: Find all CSV files in current directory

csv_files=(*.csv)

# Check if any CSV files exist
if [ ! -e "${csv_files[0]}" ]; then
    log_message "No CSV files found in current directory."
    exit 0
fi

log_message "Found ${#csv_files[@]} CSV file(s) to archive"
log_separator

# Step 3: Process each CSV file
archived_count=0

for csv_file in "${csv_files[@]}"; do
    # Skip if not a file (in case of glob expansion issues)
    if [ ! -f "$csv_file" ]; then
        continue
    fi

    # Generate timestamp (format: YYYYMMDD-HHMMSS)
    timestamp=$(date '+%Y%m%d-%H%M%S')

    # Extract filename without extension
    filename="${csv_file%.csv}"

    # Create new filename with timestamp
    new_filename="${filename}-${timestamp}.csv"

    # Define full path for archived file
    archived_path="$ARCHIVE_DIR/$new_filename"

    # Log the archiving action
    log_message "Archiving: $csv_file -> $archived_path"

    # Log file content to organizer.log
    echo "" >> "$LOG_FILE"
    echo "--- Content of $csv_file ---" >> "$LOG_FILE"
    cat "$csv_file" >> "$LOG_FILE"
    echo "" >> "$LOG_FILE"
    echo "--- End of $csv_file ---" >> "$LOG_FILE"
    log_separator

    # Move and rename the file
    mv "$csv_file" "$archived_path"

    if [ $? -eq 0 ]; then
        log_message "Successfully archived: $new_filename"
        ((archived_count++))
    else
        log_message "Failed to archive: $csv_file"
    fi

    echo "" >> "$LOG_FILE"
done


log_separator
log_message "Archival complete! $archived_count file(s) archived."
log_separator

exit 0

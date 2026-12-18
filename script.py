from pathlib import Path
import json
from collections import defaultdict


## Answers which keys appear for each event type
def discovery_table(folder_path: str | Path) -> dict:
    folder = Path(folder_path)
    unique_event_id_keys = defaultdict(set)
    for file_path in folder.iterdir():
        if not file_path.is_file() or ".json" not in file_path.name :
            continue


        with file_path.open("r", encoding="utf-8") as f:

            file_name = file_path.stem
            failed_deserialise_lines = []
            no_eventid_lines = []
            total_count = 0


            for line_number, line in enumerate(f, start=1):

                # skip empty line
                if not line.strip():
                    continue

                total_count += 1                
                try:
                    record = json.loads(line)

                    if not isinstance(record,dict) or "eventid" not in record: 
                        no_eventid_lines.append({
                            "file" : file_name,
                            "line_number" : line_number,
                            "raw_line" : record
                        })
                        continue

                    key= record['eventid']


                    unique_event_id_keys[key].update(record.keys())

                except json.JSONDecodeError as e:
                    print("Skipping malformed JSON and addint it to the count")
                    failed_deserialise_lines.append({
                        "file": file_name,
                        "line_number" : line_number,
                        "raw_line" : line.strip(),
                        "json_error" : str(e)
                    })

        return unique_event_id_keys



logs_folder = "data/raw/logs"    

test_folder = "test/"

print(discovery_table(logs_folder))
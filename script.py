from pathlib import Path
import json
from collections import defaultdict
from typing import final


## Answers which unique keys appear for each event type
def discovery_table(folder_path: str | Path) -> dict:
    folder = Path(folder_path)
    unique_event_id_keys = defaultdict(set)
    failed_deserialise_lines = []
    no_eventid_lines = []
    total_count = 0
    processed_count = 0
    empty_line_count = 0
    for file_path in folder.iterdir():
        if not file_path.is_file() or ".json" not in file_path.name :
            continue

        print(f"Processing {file_path.name}")
        with file_path.open("r", encoding="utf-8") as f:



            file_name = file_path.stem


            for line_number, line in enumerate(f, start=1):

                # skip empty line
                if not line.strip():
                    empty_line_count += 1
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
                    processed_count += 1

                except json.JSONDecodeError as e:
                    print("Skipping malformed JSON and addint it to the count")
                    failed_deserialise_lines.append({
                        "file": file_name,
                        "line_number" : line_number,
                        "json_error" : str(e)
                    })
    final_dict = {}
    failed_deserialise_count = len(failed_deserialise_lines)
    coverage = f"{round(processed_count/total_count,2)*100} %" 
    no_eventid_count = len(no_eventid_lines)

    final_dict['unique_keys_table'] = unique_event_id_keys
    final_dict['metadata'] = {}
    final_dict['metadata']['total_count'] = total_count
    final_dict['metadata']['failed_deserialise_count'] = failed_deserialise_count
    final_dict['metadata']['no_event_id_count'] = no_eventid_count
    final_dict['metadata']['empty_line_count'] = empty_line_count
    final_dict['metadata']['processed_count'] = processed_count
    final_dict['metadata']['coverage'] = coverage

    final_dict['failed_deserialise_lines'] = failed_deserialise_lines
    final_dict['no_eventid_lines'] = no_eventid_lines

    return final_dict



logs_folder = "data/raw/test"    

test_folder = "test/"

print(discovery_table(logs_folder))
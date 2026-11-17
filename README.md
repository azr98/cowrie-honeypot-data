# Cowrie honeypot data (Nov 2026)

Raw capture from a Cowrie SSH/Telnet honeypot on AWS EC2 (eu-west-2, t4g.small, Ubuntu 24.04).
Ran 2026-11-04 21:54 UTC to 2026-11-17 ~10:48 UTC, then torn down.

## Contents
- `data/raw/logs/` - Cowrie JSON event logs, one file per day (`cowrie.json.YYYY-MM-DD`).
  `cowrie.json.2026-11-17-final` is the last unrotated file, copied at shutdown. 49,527 events in total.
- `data/raw/tty/` - Cowrie TTY session recordings (replay with Cowrie's `playlog`).
  `incomplete/` holds 4 in-progress recordings that were only preserved in the S3 archive.

## Headline numbers (whole capture)
| Event | Count | Unique IPs |
|---|---|---|
| session.connect | 7,185 | 973 |
| login.failed | 4,354 | 505 |
| login.success | 908 | 460 |
| command.input | 13,818 | 411 |
| session.file_upload | 20 | 19 |
| session.file_download | 3 | 3 |
| telnet.exploit_attempt | 6 | 2 |

## Malware samples
Not in this repo. 1,768 samples (named by SHA-256) plus 3 partial SFTP uploads are kept in
`../cowrie-honeypot-quarantine/` as AES-encrypted zips (password `infected`).
Do not extract them on a workstation; use an isolated VM.

## Next
Parse into a normalised schema (`@timestamp`, `src_ip`, `user`, `command`), map to MITRE ATT&CK,
write Sigma rules, then the write-up.

"""Download NEXRAD Level II volumes from AWS for the event window.
Untested starting point: check the nexradaws docs if the API has changed."""
import nexradaws
from config import RADARS, RAW, WINDOW_START, WINDOW_END

def main():
    conn = nexradaws.NexradAwsInterface()
    for radar in RADARS:
        scans = conn.get_avail_scans_in_range(WINDOW_START, WINDOW_END, radar)
        out = RAW / "radar" / radar
        out.mkdir(parents=True, exist_ok=True)
        print(f"{radar}: {len(scans)} scans")
        conn.download(scans, str(out))

if __name__ == "__main__":
    main()

from pathlib import Path

from inspectors.disk import get_disk_usage
from inspectors.bench import find_benches, find_sites
from utils.size import human_readable_size
from inspectors.mysql import get_databases
from inspectors.report import get_database_report, get_summary


def main():
    disk = get_disk_usage()

    print("=" * 50)
    print("Developer Workspace Report")
    print("=" * 50)

    print("\nDisk Usage")
    print("-" * 50)
    print(f"Total : {human_readable_size(disk['total'])}")
    print(f"Used  : {human_readable_size(disk['used'])}")
    print(f"Free  : {human_readable_size(disk['free'])}")

    print("\nDetected Benches")
    print("-" * 50)

    home = Path.home()

    benches = find_benches(home)

    if not benches:
        print("No Frappe benches found.")

    for bench in benches:
        print(f"{bench.name:<20} {bench.path}")

    # Sites
    sites = find_sites(benches)

    print("\nDetected Sites")
    print("-" * 60)

    for site in sites:
        print(
            f"{site.name:<30}"
            f"{site.database or 'N/A':<30}"
            f"{site.bench.name}"
        )
    # Databases
    databases = get_databases()

    database_report = get_database_report(databases, sites)

    print("\nDetected Databases")
    print("-" * 80)

    for item in database_report:

        database = item["database"]
        owner = item["owner"]
        orphan = item["orphan"]

        print(
            f"{'✗' if orphan else '✓'} "
            f"{database.name:<30}"
            f"{database.size_mb:>10.2f} MB    "
            f"{owner or 'ORPHAN'}"
        )
    
    summary = get_summary(
        database_report,
        benches,
        sites,
    )
    print(summary)

if __name__ == "__main__":
    main()

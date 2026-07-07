import argparse
from pathlib import Path

from inspectors.disk import get_disk_usage
from inspectors.bench import find_benches, find_sites
from utils.size import human_readable_size
from inspectors.mysql import get_databases
from inspectors.report import get_database_report, get_summary


def parse_args():
    parser = argparse.ArgumentParser(description="Developer Workspace Report")
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show detected benches, sites and databases.",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    disk = get_disk_usage()

    print("=" * 50)
    print("Developer Workspace Report")
    print("=" * 50)

    print("\nDisk Usage")
    print("-" * 50)
    print(f"Total : {human_readable_size(disk['total'])}")
    print(f"Used  : {human_readable_size(disk['used'])}")
    print(f"Free  : {human_readable_size(disk['free'])}")

    home = Path.home()

    benches = find_benches(home)
    sites = find_sites(benches)
    databases = get_databases()
    database_report = get_database_report(databases, sites)

    summary = get_summary(
        database_report,
        benches,
        sites,
    )

    print("\n" + "=" * 50)
    print("Workspace Summary")
    print("=" * 50)

    print(f"\n{'Benches':<19}: {summary['bench_count']}")
    print(f"{'Sites':<19}: {summary['site_count']}")
    print(f"{'Databases':<19}: {summary['database_count']}")

    print(f"\n{'Orphan Databases':<19}: {summary['orphan_count']}")
    print(f"{'Recoverable Space':<19}: {human_readable_size(summary['recoverable_size'], 'MB')}")

    largest_orphan = summary["largest_orphan"]

    if largest_orphan:
        print("\nLargest Orphan")
        print("-" * 15)
        print(largest_orphan.name)
        print(human_readable_size(largest_orphan.size_mb, "MB"))

    if args.verbose:
        print("\nDetected Benches")
        print("-" * 50)

        if not benches:
            print("No Frappe benches found.")

        for bench in benches:
            print(f"{bench.name:<20} {bench.path}")

        print("\nDetected Sites")
        print("-" * 60)

        for site in sites:
            print(
                f"{site.name:<30}"
                f"{site.database or 'N/A':<30}"
                f"{site.bench.name}"
            )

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

if __name__ == "__main__":
    main()

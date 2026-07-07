from models import Database, Site


SYSTEM_DATABASES = {
    "mysql",
    "information_schema",
    "performance_schema",
    "sys",
}


def get_database_report(
    databases: list[Database],
    sites: list[Site],
):
    database_owner = {
        site.database.strip(): site.name
        for site in sites
        if site.database
    }

    report = []

    for database in databases:

        if database.name in SYSTEM_DATABASES:
            continue

        owner = database_owner.get(database.name.strip())

        report.append({
            "database": database,
            "owner": owner,
            "orphan": owner is None,
        })

    return report


def get_summary(
    database_report: list,
    benches: list,
    sites: list,
) -> dict:
    orphan_databases = [
        item
        for item in database_report
        if item["orphan"]
    ]

    recoverable_size = sum(
        item["database"].size_mb
        for item in orphan_databases
    )

    largest_orphan = None

    if orphan_databases:
        largest = max(
            orphan_databases,
            key=lambda item: item["database"].size_mb,
        )
        largest_orphan = largest["database"]

    return {
        "bench_count": len(benches),
        "site_count": len(sites),
        "database_count": len(database_report),
        "orphan_count": len(orphan_databases),
        "recoverable_size": recoverable_size,
        "largest_orphan": largest_orphan,
    }
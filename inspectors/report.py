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
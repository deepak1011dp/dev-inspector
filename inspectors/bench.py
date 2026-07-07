from pathlib import Path
import json
from models import Bench, Site


def find_benches(root: Path) -> list[Bench]:
    """
    Find all Frappe benches.
    """

    benches: list[Bench] = []

    for config in root.rglob("common_site_config.json"):
        bench_path = config.parent.parent

        benches.append(
            Bench(
                name=bench_path.name,
                path=bench_path,
            )
        )

    return benches


def find_sites(benches: list[Bench]) -> list[Site]:
    """
    Discover all sites inside all benches.
    """

    sites: list[Site] = []

    for bench in benches:

        sites_path = bench.path / "sites"

        if not sites_path.exists():
            continue

        for site in sites_path.iterdir():

            if not site.is_dir():
                continue

            if site.name in ("assets",):
                continue

            config = site / "site_config.json"

            if not config.exists():
                continue

            with open(config) as f:
                site_config = json.load(f)

            sites.append(
                Site(
                    name=site.name,
                    path=site,
                    database=site_config.get("db_name"),
                    bench=bench,
                )
            )

    return sites
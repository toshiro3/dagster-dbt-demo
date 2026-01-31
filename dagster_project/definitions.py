from dagster import Definitions, define_asset_job, in_process_executor
from dagster_dbt import DbtCliResource

from .assets import my_dbt_assets
from .project import dbt_project


dbt_job = define_asset_job(
    name="dbt_job",
    selection="*",
    executor_def=in_process_executor,
)

defs = Definitions(
    assets=[my_dbt_assets],
    jobs=[dbt_job],
    resources={
        "dbt": DbtCliResource(
            project_dir=dbt_project.project_dir,
            profiles_dir=dbt_project.profiles_dir,
        ),
    },
)
# ClusterPaper IFG — Research Publication Analytics

An end-to-end data engineering and unsupervised machine learning project for exploring academic publications.

## Project goal

Consolidate academic publication data from institutional repositories into an analytical data mart, identify groups of documents with related characteristics, and make publication patterns accessible through BI dashboards. Developed for the Applied AI postgraduate program at Instituto Federal de Goiás (IFG).

## Technology stack

| Layer | Technologies |
| --- | --- |
| Collection and orchestration | Python, Apache Airflow, Docker, AWS Lambda |
| Storage and query | Amazon S3, AWS Glue/Athena |
| Data engineering | Databricks, dbt, SQL, staged/bronze/silver/gold layers |
| Machine learning | Python notebooks, self-organizing maps (SOM), MiniSom |
| Analytics | Qlik Sense |

## Technical approach

1. **Ingestion:** crawler functions collect publication links, metadata, documents and tables of contents; Airflow coordinates cloud tasks.
2. **Transformation:** clean and consolidate text and structured attributes; integrate publication and faculty data using dbt.
3. **Analytical modeling:** organize the data into staging, bronze, silver and gold layers, including publishing facts and advisor/calendar dimensions.
4. **Feature engineering:** prepare publication features for similarity analysis, including textual and academic attributes.
5. **Unsupervised learning:** train and compare self-organizing map implementations (manual and MiniSom) to represent publication similarity in a low-dimensional topology.
6. **Presentation:** use Qlik Sense applications for exploratory analysis and interpretation of the SOM results.

## Repository guide

| Directory | Purpose |
| --- | --- |
| [airflow/](airflow/) | Docker environment, DAGs, Lambda crawler code and dbt project |
| [airflow/dbt/clusterpaperifg/](airflow/dbt/clusterpaperifg/) | Transformation models and publishing datamart |
| [databricks_notebooks/](databricks_notebooks/) | Feature engineering, training and analytical data movement |
| [Qlik Sense/](<Qlik Sense/>) | Exploratory and SOM analysis applications |
| [docs/](docs/) | Final academic report, project presentation and design material |

Start with the [project report](<docs/Cluster Paper IFG.pdf>) and [presentation](<docs/Apresentacao Cluster Paper IFG.pdf>). Reproduction requires the authorized AWS and Databricks environment, configured external credentials, access to the source data and Qlik Sense to open the QVF files. The repository contains project artifacts rather than a standalone turnkey installer.

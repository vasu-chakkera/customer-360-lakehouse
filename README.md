\# Customer 360 Lakehouse (Azure Databricks + Delta Lake)



This project implements a simple \*\*Customer 360 Lakehouse\*\* using \*\*Azure Databricks\*\* and \*\*Delta Lake\*\* with a medallion architecture (\*\*Bronze / Silver / Gold\*\*).



It demonstrates:

\- Ingesting raw customer, product, and order data into a Bronze (raw) layer

\- Cleaning and standardizing data into a Silver (curated) layer

\- Building a dimensional Gold layer with `dim\_customer`, `dim\_product`, and `fact\_sales`

\- Enabling analytics scenarios such as revenue by customer, segment, country, and product category



\## Tech Stack



\- Azure Databricks (Community or Workspace)

\- Apache Spark / PySpark

\- Delta Lake

\- Medallion Architecture (Bronze / Silver / Gold)

\- CSV source files



\## Folder Structure



Planned structure:



```text

customer-360-lakehouse/

├── README.md

├── data/

│   ├── customers.csv

│   ├── orders.csv

│   └── products.csv

└── notebooks/

&nbsp;   ├── 01\_bronze\_ingest.py

&nbsp;   ├── 02\_silver\_transform.py

&nbsp;   └── 03\_gold\_modeling.py




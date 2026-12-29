## How InsightIQ Works

InsightIQ transforms raw sales data into meaningful business insights through the following workflow.

### Project Workflow

1. **Raw Data Collection**
   - Global Superstore Dataset from Kaggle.
   - 51,290 records and 24 columns.

2. **Data Cleaning (Python)**
   - Used Pandas and NumPy.
   - Handled missing values and corrected data types.
   - Prepared cleaned data for analysis.

3. **Data Analysis (MySQL)**
   - Imported cleaned data into MySQL.
   - Performed SQL queries.
   - Analyzed sales, profit, customers, products and regions.

4. **Data Visualization (Power BI)**
   - Created an interactive dashboard.
   - Displayed sales, profit and order KPIs.
   - Visualized category, region and segment performance.
   - Added an interactive year slicer.

5. **Business Insights**
   - Identified sales trends.
   - Evaluated business performance.
   - Generated business recommendations.

### Workflow Architecture

Raw Dataset → Python Data Cleaning → MySQL Analysis → Power BI Dashboard → Business Insights

### ER Diagram

The conceptual ER diagram represents the main entities and their relationships:

- Customers
- Orders
- Products
- Geography
- OrderDetails

**Note:** The current MySQL implementation uses a single `sales` table. The ER diagram represents a conceptual data model, not the current physical database schema.<img width="1536" height="1024" alt="InsightIQ_ From Data to Insights" src="https://github.com/user-attachments/assets/1c545516-fc38-4a06-847d-670bc9d614f0" />
<img width="1536" height="1024" alt="InsightIQ_ From Data to Insights" src="https://github.com/user-attachments/assets/4adba4aa-dcf1-42fc-8f2b-b2430464c621" />

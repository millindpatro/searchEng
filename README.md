1. Web Crawling

The crawler starts from a seed URL, visits web pages, extracts content, and follows links to discover additional pages.

2. Indexing

Extracted text data is processed and stored in a SQLite database. Words are mapped to web pages to allow efficient searching.

3. Search and Ranking

When a user enters a query, the application searches indexed words and ranks pages based on keyword frequency.

4. User Interface

The Flask web application handles user requests and displays search results dynamically in the browser.


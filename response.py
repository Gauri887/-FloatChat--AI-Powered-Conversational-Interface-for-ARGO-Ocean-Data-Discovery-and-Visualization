import time
from rag_system import RAGSQLQueryExecutor

# Initialize system
executor = RAGSQLQueryExecutor()

# Test queries
queries = [
    "Show me the latest temperature and salinity profiles",
            "What are the average temperatures below 500m depth?",
            "Find the nearest floats to Mumbai, India",
            "Plot temperature vs depth for recent data",
            "Show salinity trends over the past month",
            "What's the temperature range at 1000m depth?",
            "Show the latest salinity values for each float",
            "What is the average temperature for each float?",
            "Show locations of floats recorded in the last 7 days",
            "Show temperature and salinity below 2000m depth"
]

response_times = []

print("\nRunning Response Time Evaluation...\n")

for q in queries:

    start = time.time()

    response = executor.query_with_rag(q)

    end = time.time()

    rt = end - start

    response_times.append(rt)

    print("Query:", q)
    print("Response Time:", round(rt,2), "seconds\n")

# Average response time
avg_time = sum(response_times) / len(response_times)

print("Average Response Time:", round(avg_time,2), "seconds")
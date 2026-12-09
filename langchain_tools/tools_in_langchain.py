#built in tools - DuckDuckGo Search

from langchain_community.tools import DuckDuckGoSearchRun
search_tools = DuckDuckGoSearchRun()
results = search_tools.invoke('top news in india today')
print(results)
print(search_tools.name)
print(search_tools.description)
print(search_tools.args)
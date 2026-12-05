from langchain_text_splitters import CharacterTextSplitter   

text = """ As you can see in the SQL statement above, string values must be written with apostrophes.

Numeric values can be written without apostrophes, but you can include them if you want.
To insert multiple rows of data, we use the same INSERT INTO statement, but with multiple values:"""

splitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap=0,
    separator=''
)

result =splitter.split_text(text)
print(result)
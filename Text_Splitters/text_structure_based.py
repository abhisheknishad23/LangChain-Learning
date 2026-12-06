from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """ Pyaar kar ni ya mahiya main te yaad kar ni ya
Pyaar kar ni ya mahiyaa main te yaad kar ni ya
Pyaar kar ni ya mahiya main te yaad kar ni ya
Pyaar kar ni ya mahiyaa main te yaad kar ni ya

Tenu samne bitha ke tasveer banva
Ji karda mera tenu vekhi jawa
Rab kolo maanga khaira teri aa
Har vele maanga khaira teri aa

Khairaan maangiya main teri rab kolo
Mehriya maangiya main teri rab kolo
Rab kolo maanga khaira teri aa
Har vele maanga khaira teri aa"""

#initialize the splitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
)

#perform the split
chunks = splitter.split_text(text)

print(len(chunks))
print(chunks)
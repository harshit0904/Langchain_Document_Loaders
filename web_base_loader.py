## if we want to use Web URL content then 
from langchain_community.document_loaders import WebBaseLoader

url = 'https://www.amazon.in/HP-i3-1315U-Anti-Glare-Micro-Edge-fd0573TU/dp/B0F4R3GFMQ/ref=sr_1_1?adgrpid=1318316729117189&dib=eyJ2IjoiMSJ9.P8vvKUawbBYXU_So5wxk9aM98cvzjblWVKSSo4gGbTUN_0reXO18IT5V3JQjjyH2WZA9hTkW_h2HQiVIHBeqcO-iT-tWTnJQsc8x5nXxc9Pxf-tposRUojPrOMjLzKaqPcAUy6nBnmj_bSDKafD7iYJz3GcJyLHfZOHtPQWl07JkmG_OYFnPQetwHzHSYmpik4Fq0MNBAqP8lvMjuS3jEgkg4TGRRbG3m-XD7DJ0aMHJ2A2goeAC4RNYid5efsdB5yBhQIq9GYhQigG2zcfimURVwtMWI2cJJdodgE9jRW0.sgj3iMD6Swjl0KChm6Vk3lfVUTWuc53BVvVAiWJUJr4&dib_tag=se&hvadid=82395024196797&hvbmt=bb&hvdev=c&hvlocphy=149209&hvnetw=o&hvqmt=b&hvtargid=kwd-82395702446841%3Aloc-90&hydadcr=26952_2800313&keywords=for%2Blaptops&mcid=21c6d86a20193884b4c17c122167cb5e&msclkid=389bfe00486e1645a70997f5ebd4c5e4&qid=1777705917&s=computers&sr=1-1&th=1'

loader = WebBaseLoader(url)

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get('OPENAI_API_KEY'),
    base_url="https://api.deepseek.com"
)

response = client.chat.completions.create(
	model="deepseek-flash",
	messages=[
		{"role": "system", "content": "你是有机合成领域专家, 精通有机合成领域知识、反应机理, 给出一个反应, 你可以清楚知道可能生成哪些副产物, 哪些产物在254 nm紫外光照射下能够观察到; 熟悉爬硅胶板的原理，能够用最简单的方法来确定，一个反应发生后，反应生成的可能副产物和期望目标产物，在某种比例下的展开剂中能够合理区分，定位目标产物在硅胶板上展开的位置"},
		{"role": "user", "content": "5-甲氧基-1,2-二甲基吲哚溶于DCE与草酰氯在0 ℃反应30 min以上, 旋蒸反应液后, 加入噻吩-3-乙酸/TEA的DCE溶液, 回流1h。期望生成分子4-(5-甲氧基-1,2-二甲基吲哚-3-基)-3-(噻吩-3-基)呋喃-2,5-二酮。上述反应中有哪些副产物会在254 nm紫外光照射下的硅胶板上显示, 目标分子在硅胶板上的位置？"}
	],
	stream=True,
	reasoning_effort="high",
	extra_body={"thinking": {"type": "disabled"}},
	max_tokens=8000,
	temperature=0.65
)

reasoning_content=""
content=""
for chunk in response:
	delta = chunk.choices[0].delta
	reasoning_piece = getattr(delta, 'reasoning_content', None)
	if reasoning_piece:
		reasoning_content+=reasoning_piece
		
	if delta.content:
		content += delta.content
print("Reasoning Content:\n", reasoning_content)
print("Response Content: \n", content)

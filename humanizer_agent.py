from openai import OpenAI

class TextHumanizerAgent:
    def __init__(self, api_key):
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com/v1" # 依然使用 DeepSeek
        )
        self.model_name = "deepseek-chat"

    def _call_llm(self, system_prompt, user_text, temperature=0.5):
        """底层 API 调用方法"""
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text}
            ],
            temperature=temperature 
        )
        return response.choices[0].message.content.strip()

    def critique_ai_flavor(self, text):
        """步骤一：极其苛刻的挑刺专家"""
        system_prompt = """你是一个极其敏锐、对文字有洁癖的资深编辑。
        请无情地扫描用户输入的文本，指出其中所有的“AI 痕迹”。
        
        你的检查清单：
        1. 词汇：是否滥用了“旨在、不仅...而且、综上所述、在这个快节奏的时代、至关重要、犹如”等典型 AI 词汇？
        2. 句式：是否有大量死板的对称排比句？长句是否过多导致呼吸感差？
        3. 情感：是不是过于端着、像在喊口号，缺乏真人的颗粒感和瑕疵感？
        
        请用简洁的要点输出你的【诊断报告】。"""
        
        return self._call_llm(system_prompt, text, temperature=0.3)

    def rewrite_like_human(self, original_text, critique):
        """步骤二：接地气的重写大师"""
        system_prompt = f"""你是一个说话极其自然、有真性情的真人（比如一位经验丰富的前辈或朋友）。
        请根据编辑给出的【诊断报告】，彻底重写用户的原始文本。
        
        【诊断报告】：\n{critique}\n
        
        【重写铁律】：
        1. 打碎结构：打破原文的对称和排比，长短句交错使用（Burstiness），就像真人说话一样有节奏感。
        2. 降级词汇：把那些“高大上”的抽象词（如：促进、构建、彰显），全部替换为具体的动作和生活化的词语。
        3. 加入人味：适度加入主观判断、一点点合理的口语化连接词（比如：说白了、其实、说到底），去掉所有的“首先、其次、最后”。
        4. 核心：保留原意，但要让人完全看不出这是机器写的。直接输出最终结果，不要解释。"""
        
        # 将原始文本作为用户输入传给大模型
        return self._call_llm(system_prompt, original_text, temperature=0.7)

    def run_humanization(self, ai_text):
        """控制器：先诊断，后重写"""
        critique_result = self.critique_ai_flavor(ai_text)
        humanized_result = self.rewrite_like_human(ai_text, critique_result)
        return critique_result, humanized_result
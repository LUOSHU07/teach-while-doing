# 教学设计的证据基础（teach-while-doing）

本文件记录 teach-while-doing skill 中「分档」「可执行项约束」「自检」等设计规则的文献依据。

## 1. 认知学徒制（Cognitive Apprenticeship）

- **来源**：Collins, Brown & Newman (1989). *Cognitive apprenticeship: Teaching the crafts of reading, writing, and mathematics*.
- **六要素**：示范（modeling）、教练（coaching）、脚手架（scaffolding）、撤除（fading）、表达（articulation）、反思（reflection）。
- **对应**：「边做边讲」= 示范 + 教练；A/B/C 分档 = 撤除；结尾自检 = 表达 + 反思。
- **实证缺口**：手术教学研究（Ong et al., 2015）发现 modeling/coaching/scaffolding 常被执行，articulation/reflection 常被省略——而后者才是「教会用户独立复现」的关键。因此 skill 必须显式要求结尾自检，不能依赖 agent 自发产出。

## 2. 辅助困境（Assistance Dilemma）

- **来源**：Koedinger & Aleven (2007). *Exploring the assistance dilemma in experiments with cognitive tutors*. Educational Psychology Review, 19(3), 239–264.
- **要点**：帮助太少阻碍进展，帮助太多绕过有效认知努力（productive effort）。
- **对应**：分档就是在「直接给答案」与「给可执行步骤」之间按任务难度平衡。

## 3. 脚手架五级量表（Scaffolding Level）

- **来源**：Lee, Baek, Park & Shin (2026). *LLM Pedagogical Behavior in AI Tutoring Interactions*. Findings of EMNLP 2026.
- **量表**：L0 无实质帮助 / L1 提问 / L2 提示 / L3 解释 / L4 直接解出。
- **关键实证**：未加教学指令的通用 LLM，>95% 回答落在 L3/L4，几乎不做 L1/L2。默认行为是「代办」而非「教学」。
- **对应**：本 skill 的存在必要性；自检时用该量表核对教学段档位（应落在 L2/L3，给 L4 时必须同时给可复现步骤）。

## 4. 渐进撤除（Fading / Faded Worked Examples）

- **来源**：Booth et al. (2015); SAGE（Tran et al., 2026, AAAI）。
- **要点**：随着学习者自主性/掌握度增加，逐步减少支持。
- **对应**：A/B/C 三档就是 fading 的离散化操作。

## 5. 证据-决策-反馈（Evidence-Decision-Feedback, EDF）

- **来源**：Cohn et al. (2026). *Evidence-Decision-Feedback: Theory-Driven Adaptive Scaffolding for LLM Agents*. arXiv:2602.01415。
- **三条可迁移原则**：(a) 按学习者掌握度自适应而非固定策略；(b) 随掌握度撤除脚手架；(c) 反馈可追溯。
- **过度依赖证据**（Cohn et al. 2026 引述）：Kosmyna et al. (2025) 报告 83% 学生无法复述自己的作业；Zhou et al. (2025) 发现 LLM 反馈在撤除后学习收益消失。
- **对应**：教学必须让用户至少动手复现一次，不能只交付可读结果。

## 5b. 工具 / 导师 / 拐杖（Tool / Tutor / Crutch）

- **来源**：Liu, D. (2026). *Tool, tutor, or crutch? A grounded theory of cognitive scaffolding and offloading in AI-assisted programming education*. International Journal of STEM Education.
- **要点**：同一个 agent 在不同使用方式下可充当工具（tool）、导师（tutor）或拐杖（crutch）；inquiry-oriented 用法对应更深层学习，直接索要答案对应认知卸载（offloading）。
- **对应**：skill 的教学段应引导用户走向「工具/导师」用法，而不是默认代办（拐杖）。

## 6. 教中学（Protégé Effect / Learning by Teaching）

- **来源**：Kobayashi (2018). *Learning by Preparing-to-Teach and Teaching: A Meta-Analysis*. Japanese Psychological Research.
- **效应量**：备课 g=0.35；备课 + 实际教 g=0.56。
- **对应**：结尾「讲回来」的自检比单纯读笔记更有效。

## 7. 有效失败（Productive Failure）

- **来源**：Kapur, M. (2008). Productive failure. *Cognition and Instruction*, 26(3), 379–424. https://doi.org/10.1080/07370000802212669
- **要点**：让学习者先在没有脚手架的情况下尝试劣构（ill-structured）问题，即使当场失败，其后的近迁移/远迁移表现仍优于「先讲解后练习」组。「失败」本身不产生学习，产生学习的是失败后对关键特征的注意、讨论与组织。
- **对应**：「诊断」步骤不先给答案、让用户尝试；以及「独立复现」必须真的自己做一遍而不是看答案。注意边界——有效失败要求事后有结构化讲解收口，不是放任卡死。

## 8. 专家逆转效应（Expertise Reversal Effect）

- **来源**：Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.
- **要点**：对新手有效的详细指导，对已具备知识的学习者会变成冗余认知负荷，反而降低效果。支持强度必须随掌握度反向调整。
- **对应**：「撤除依据」按画像状态升降支持档位（上次独立完成 → 本次减支持；上次未验证 → 本次仍给提示），以及「延迟抽查」不重复整套教学。

## 9. 无护栏的生成式 AI 会损害学习（Guardrails）

- **来源**：Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS*, 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122
- **要点**：近千名高中生实地实验。有 AI 辅助时练习成绩大幅提升（GPT Base +48%，带护栏的 GPT Tutor +127%），但撤走 AI 后，无护栏组比从未使用过 AI 的对照组低 17%——即「练习时更强、独立时更弱」。带护栏（只给教师设计的提示、不直接给答案）可基本消除该损害。
- **对应**：本 skill 的 L2 提示优先、以及「只给可读结果不给可执行步骤即视为代办而非教学」；也是「教学必须让用户动手复现一次」这条硬规则的直接依据。

## 参考文献

- Collins, A., Brown, J. S., & Newman, S. E. (1989). Cognitive apprenticeship: Teaching the crafts of reading, writing, and mathematics. In L. B. Resnick (Ed.), *Knowing, Learning, and Instruction* (pp. 453–494). Erlbaum.
- Koedinger, K. R., & Aleven, V. (2007). Exploring the assistance dilemma in experiments with cognitive tutors. *Educational Psychology Review*, 19(3), 239–264.
- Ong, C. C. P., Dodds, A., & Nestel, D. (2015). Beliefs and values about intra-operative teaching and learning. *Advances in Health Sciences Education*. https://doi.org/10.1007/s10459-015-9654-5
- Lee, S., Baek, J., Park, J., & Shin, D. (2026). LLM pedagogical behavior in AI tutoring interactions. *Findings of EMNLP 2026*. https://aclanthology.org/2026.findings-emnlp.810.pdf
- Booth, J. L., McGinn, K. M., Young, L. K., & Barbieri, C. (2015). Simple practice doesn't always make perfect: Evidence from the worked example effect. *Policy Insights from the Behavioral and Brain Sciences*. https://doi.org/10.1177/2372732215601691
- Tran, V. K., et al. (2026). SAGE: A compositional multi-agent LLM framework with pedagogical reasoning for structured collaborative problem solving. *AAAI*. https://ojs.aaai.org/index.php/AAAI/article/view/42120/46081
- Cohn, C., Guo, S., Rayala, S., et al. (2026). Evidence-Decision-Feedback: Theory-driven adaptive scaffolding for LLM agents. *arXiv:2602.01415*. https://arxiv.org/abs/2602.01415
- Liu, D. (2026). Tool, tutor, or crutch? A grounded theory of cognitive scaffolding and offloading in AI-assisted programming education. *International Journal of STEM Education*. https://doi.org/10.1186/s40594-025-00592-w
- Pradeep, R. M. M. (2026). Scaffolding and fading generative AI support shapes dependency and anxiety among undergraduate law students. *Preprint*. https://www.researchsquare.com/article/rs-10503738/v1.pdf
- Kobayashi, K. (2018). Learning by preparing-to-teach and teaching: A meta-analysis. *Japanese Psychological Research*. https://doi.org/10.1111/jpr.12221
- Kapur, M. (2008). Productive failure. *Cognition and Instruction*, 26(3), 379–424. https://doi.org/10.1080/07370000802212669
- Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS*, 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122

<p align="center">
  <h1 align="center">🆓 Бесплатные LLM API</h1>
  <p align="center"><strong>70+ поставщиков · 8 регионов · Постоянные бесплатные уровни + пробные кредиты</strong></p>
</p>

<p align="center">
  <a href="https://www.freellm.site" target="_blank" rel="noopener"><img src="https://img.shields.io/badge/🌐_Сайт-freellm.site-6366f1?style=for-the-badge" alt="Сайт"/></a>
  <a href="https://github.com/khushaljethava/freellm-apis" target="_blank" rel="noopener"><img src="https://img.shields.io/github/stars/khushaljethava/freellm-apis?style=for-the-badge&color=f59e0b" alt="Stars"/></a>
  <img src="https://img.shields.io/badge/Поставщики-70%2B-ec4899?style=for-the-badge" alt="70+ поставщиков"/>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.zh.md">简体中文</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.es.md">Español</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.pt.md">Português</a> · <a href="README.ar.md">العربية</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <strong>Русский</strong>
</p>

---

## Почему этот проект существует

Найти бесплатный LLM API не должно означать поиск по десяткам сайтов, регистрацию на пяти платформах или угадывание, какой бесплатный уровень ещё работает.

Этот репозиторий — **структурированный, машиночитаемый каталог** каждого бесплатного LLM API — с требованиями к кредитным картам, базовыми URL и прямыми ссылками на API-ключи.

- ✅ **Варианты без карты — в первую очередь** — чётко показывает, какие поставщики не требуют платёжных данных
- ✅ **Совместимость с OpenAI** — все поставщики работают как замена `baseURL`
- ✅ **70+ поставщиков** — глобальные, Индия, Китай, Япония, Корея, Европа, Ближний Восток, ЮВА
- ✅ **Машиночитаемые данные** — структурированный JSON в `data/providers.json`

---

## ⚡ Как использовать — 3 шага

**1. Выберите поставщика** — см. [Каталог поставщиков](#-каталог-поставщиков). Начните с **Groq** (без кредитной карты, 30 запросов/мин бесплатно).

**2. Получите API-ключ** — нажмите любую ссылку `Получить →`, зарегистрируйтесь по email, скопируйте ключ. Менее 1 минуты.

**3. Подключитесь** — вставьте Base URL + ID модели в свой инструмент.

---

## 🚀 Быстрый старт — 30 секунд

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",  # бесплатно, без кредитной карты
    api_key="ВАШ_GROQ_КЛЮЧ",                    # получите на console.groq.com/keys
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "Привет!"}],
)
print(response.choices[0].message.content)
# Бесплатный уровень Groq: 30 запросов/мин, 14 400 запросов/день
```

### curl

```bash
curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"llama-3.3-70b-versatile","messages":[{"role":"user","content":"Привет!"}]}'
```

---

## 📋 Каталог поставщиков

### ⚡ Постоянные бесплатные уровни

**Неограниченный бесплатный доступ** (с ограничением скорости) — без срока истечения.

<!-- BEGIN_PERMANENT -->
| Поставщик | Модели | Карта? | Макс. контекст | Получить ключ |
|---|---|---|---|---|
| [OpenRouter](https://www.freellm.site/ru/providers/openrouter/?utm_source=github&utm_medium=readme) | 16 | 📧 Email | 1M | [Получить →](https://openrouter.ai/workspaces/default/keys) |
| [Google Gemini](https://www.freellm.site/ru/providers/google_gemini/?utm_source=github&utm_medium=readme) | 11 | ✅ Нет | 1M | [Получить →](https://aistudio.google.com/app/apikey) |
| [OpenCode Zen](https://www.freellm.site/ru/providers/opencode_zen/?utm_source=github&utm_medium=readme) | 10 | 📧 Email | 1M | [Получить →](https://opencode.ai/auth) |
| [Groq](https://www.freellm.site/ru/providers/groq/?utm_source=github&utm_medium=readme) | 9 | ✅ Нет | 131K | [Получить →](https://console.groq.com/keys) |
| [Cloudflare Workers AI](https://www.freellm.site/ru/providers/cloudflare/?utm_source=github&utm_medium=readme) | 8 | ✅ Нет | 1M | [Получить →](https://dash.cloudflare.com/profile/api-tokens) |
| [OVHcloud AI Endpoints](https://www.freellm.site/ru/providers/ovhcloud_ai/?utm_source=github&utm_medium=readme) | 8 | ✅ Нет | 262K | [Получить →](https://endpoints.ai.cloud.ovh.net) |
| [ElevenLabs](https://www.freellm.site/ru/providers/elevenlabs/?utm_source=github&utm_medium=readme) | 6 | ✅ Нет | — | [Получить →](https://elevenlabs.io/app/sign-up) |
| [OrcaRouter](https://www.freellm.site/ru/providers/orcarouter/?utm_source=github&utm_medium=readme) | 6 | 📧 Email | — | [Получить →](https://www.orcarouter.ai/models) |
| [Cohere](https://www.freellm.site/ru/providers/cohere/?utm_source=github&utm_medium=readme) | 5 | ✅ Нет | 256K | [Получить →](https://dashboard.cohere.com/api-keys) |
| [NVIDIA NIM](https://www.freellm.site/ru/providers/nvidia_nim/?utm_source=github&utm_medium=readme) | 5 | 📱 Телефон | 1M | [Получить →](https://build.nvidia.com/settings/api-keys) |
| [SambaNova Cloud](https://www.freellm.site/ru/providers/sambanova/?utm_source=github&utm_medium=readme) | 5 | 📧 Email | 131K | [Получить →](https://cloud.sambanova.ai/apis) |
| [Zhipu AI](https://www.freellm.site/ru/providers/zhipu_ai/?utm_source=github&utm_medium=readme) | 5 | ✅ Нет | 200K | [Получить →](https://bigmodel.cn) |
| [ModelScope](https://www.freellm.site/ru/providers/modelscope/?utm_source=github&utm_medium=readme) | 5 | 📧 Email | 1M | [Получить →](https://modelscope.cn/my/myaccesstoken) |
| [Zenmux](https://www.freellm.site/ru/providers/zenmux/?utm_source=github&utm_medium=readme) | 5 | 📧 Email | 524K | [Получить →](https://zenmux.ai) |
| [Mistral AI](https://www.freellm.site/ru/providers/mistral/?utm_source=github&utm_medium=readme) | 4 | ✅ Нет | 256K | [Получить →](https://console.mistral.ai/api-keys) |
| [LLM7.io](https://www.freellm.site/ru/providers/llm7/?utm_source=github&utm_medium=readme) | 4 | ✅ Нет | 400K | [Получить →](https://dash.llm7.io) |
| [AI Singapore (SEA-LION)](https://www.freellm.site/ru/providers/ai_singapore/?utm_source=github&utm_medium=readme) | 4 | 📧 Email | 262K | [Получить →](https://playground.sea-lion.ai) |
| [Z.ai](https://www.freellm.site/ru/providers/zai/?utm_source=github&utm_medium=readme) | 3 | ✅ Нет | 200K | [Получить →](https://z.ai/manage-apikey/apikey-list) |
| [SiliconFlow (CN)](https://www.freellm.site/ru/providers/siliconflow_cn/?utm_source=github&utm_medium=readme) | 1 | 📧 Email | 262K | [Получить →](https://siliconflow.cn) |
| [SenseNova](https://www.freellm.site/ru/providers/sensenova/?utm_source=github&utm_medium=readme) | 1 | 📱 Телефон | — | [Получить →](https://platform.sensenova.cn/login) |
| [iFlytek Spark](https://www.freellm.site/ru/providers/iflytek_spark/?utm_source=github&utm_medium=readme) | 1 | 📧 Email | 8K | [Получить →](https://console.xfyun.cn/services/cbm) |
| [Pollinations](https://www.freellm.site/ru/providers/pollinations/?utm_source=github&utm_medium=readme) | 1 | ✅ Нет | 131K | [Получить →](https://enter.pollinations.ai) |
| AI4Bharat | 0 | ✅ Нет | — | [Получить →](https://ai4bharat.iitm.ac.in) |
| BharatGen | 0 | ✅ Нет | — | [Получить →](https://bharatgen.com) |
| Wrtn Technologies | 0 | ✅ Нет | — | [Получить →](https://wrtn.ai) |
| H Company | 0 | 📧 Email | — | [Получить →](https://portal.hcompany.ai) |
| DeepL API | 0 | ✅ Нет | — | [Получить →](https://developers.deepl.com) |
| Falcon (TII) | 0 | ✅ Нет | — | [Получить →](https://falconllm.tii.ae) |
| Merkium | 0 | ✅ Нет | — | [Получить →](https://chat.merkium.nl) |

<!-- END_PERMANENT -->

### 💰 Бесплатные кредиты при регистрации

<!-- BEGIN_CREDITS -->
| Поставщик | Кредиты | Срок | Карта? | Получить ключ |
|---|---|---|---|---|
| [xAI (Grok)](https://www.freellm.site/ru/providers/xai/?utm_source=github&utm_medium=readme) | $25 | monthly | 📧 Email | [Получить →](https://console.x.ai) |
| [Baichuan AI](https://www.freellm.site/ru/providers/baichuan/?utm_source=github&utm_medium=readme) | $11 | 3 months | 📧 Email | [Получить →](https://platform.baichuan-ai.com) |
| [AI21 Labs](https://www.freellm.site/ru/providers/ai21/?utm_source=github&utm_medium=readme) | $10 | 3 months | ✅ Нет | [Получить →](https://www.ai21.com) |
| [Novita AI](https://www.freellm.site/ru/providers/novita_ai/?utm_source=github&utm_medium=readme) | $10 | 90 days | ✅ Нет | [Получить →](https://novita.ai) |
| [Upstage AI](https://www.freellm.site/ru/providers/upstage_ai/?utm_source=github&utm_medium=readme) | $10 | never | ✅ Нет | [Получить →](https://console.upstage.ai) |
| [Cerebras](https://www.freellm.site/ru/providers/cerebras/?utm_source=github&utm_medium=readme) | $5 | 30 days | 💳 Да | [Получить →](https://cloud.cerebras.ai/) |
| [DeepSeek](https://www.freellm.site/ru/providers/deepseek/?utm_source=github&utm_medium=readme) | $5 | on signup | 📧 Email | [Получить →](https://platform.deepseek.com/api_keys) |
| Nscale | $5 | on signup | 📧 Email | [Получить →](https://console.nscale.com/) |
| [Sarvam AI](https://www.freellm.site/ru/providers/sarvam_ai/?utm_source=github&utm_medium=readme) | $1.1 | never | 📧 Email | [Получить →](https://dashboard.sarvam.ai) |
| [Fireworks AI](https://www.freellm.site/ru/providers/fireworks/?utm_source=github&utm_medium=readme) | $1 | never | ✅ Нет | [Получить →](https://app.fireworks.ai/settings/users/api-keys) |
| [Nebius Token Factory](https://www.freellm.site/ru/providers/nebius/?utm_source=github&utm_medium=readme) | $1 | 30 days | 💳 Да | [Получить →](https://tokenfactory.nebius.com) |
| [SiliconFlow](https://www.freellm.site/ru/providers/siliconflow/?utm_source=github&utm_medium=readme) | $1 | never | 📧 Email | [Получить →](https://cloud.siliconflow.com) |
| [Stability AI](https://www.freellm.site/ru/providers/stability_ai/?utm_source=github&utm_medium=readme) | $0.25 | never | ✅ Нет | [Получить →](https://platform.stability.ai) |
| [Hugging Face](https://www.freellm.site/ru/providers/huggingface/?utm_source=github&utm_medium=readme) | $0.1 | monthly | ✅ Нет | [Получить →](https://huggingface.co/settings/tokens) |
| Replicate | — | — | ✅ Нет | [Получить →](https://replicate.com) |
| Fal AI | — | varies (1 week to 1 year) | ✅ Нет | [Получить →](https://fal.ai) |
| [Vercel AI Gateway](https://www.freellm.site/ru/providers/vercel_ai_gateway/?utm_source=github&utm_medium=readme) | — | monthly | 📧 Email | [Получить →](https://vercel.com/ai-gateway) |
| [Baseten](https://www.freellm.site/ru/providers/baseten/?utm_source=github&utm_medium=readme) | — | never | ✅ Нет | [Получить →](https://app.baseten.co/signup) |
| Krutrim AI | — | never | 📧 Email | [Получить →](https://www.olakrutrim.com) |
| CoRover BharatGPT | — | never | 📧 Email | [Получить →](https://corover.ai) |
| Gnani.ai | — | never | 📧 Email | [Получить →](https://gnani.ai) |
| Soket AI | — | never | 📧 Email | [Получить →](https://soket.ai) |
| Neysa AI | — | never | 📧 Email | [Получить →](https://neysa.ai) |
| [Alibaba DashScope](https://www.freellm.site/ru/providers/alibaba_dashscope/?utm_source=github&utm_medium=readme) | — | 90 days | ✅ Нет | [Получить →](https://bailian.console.aliyun.com) |
| [Alibaba Model Studio](https://www.freellm.site/ru/providers/alibaba_model_studio/?utm_source=github&utm_medium=readme) | — | 90 days | 📧 Email | [Получить →](https://modelstudio.console.alibabacloud.com) |
| MiniMax | — | never | 📧 Email | [Получить →](https://platform.minimax.io) |
| [Tencent Hunyuan](https://www.freellm.site/ru/providers/tencent_hunyuan/?utm_source=github&utm_medium=readme) | — | 1 year | 📧 Email | [Получить →](https://console.cloud.tencent.com/hunyuan) |
| [Baidu ERNIE](https://www.freellm.site/ru/providers/baidu_ernie/?utm_source=github&utm_medium=readme) | — | 3 months | 📧 Email | [Получить →](https://console.bce.baidu.com/qianfan) |
| [StepFun](https://www.freellm.site/ru/providers/stepfun/?utm_source=github&utm_medium=readme) | — | never | 📧 Email | [Получить →](https://platform.stepfun.com) |
| Volcengine Ark | — | — | 📧 Email | [Получить →](https://console.volcengine.com/ark) |
| Huawei Cloud Pangu | — | never | 📧 Email | [Получить →](https://www.huaweicloud.com) |
| [Naver HyperCLOVA X](https://www.freellm.site/ru/providers/naver_hyperclova/?utm_source=github&utm_medium=readme) | — | never | 📧 Email | [Получить →](https://clovastudio.ncloud.com) |
| LG EXAONE | — | never | 📧 Email | [Получить →](https://www.lgresearch.ai) |
| SK Telecom A.X | — | never | 📧 Email | [Получить →](https://www.sktelecom.com) |
| LightOn | — | never | 📧 Email | [Получить →](https://lighton.ai/pricing) |
| [Scaleway AI](https://www.freellm.site/ru/providers/scaleway_ai/?utm_source=github&utm_medium=readme) | — | never | 💳 Да | [Получить →](https://console.scaleway.com/generative-api/models) |
| Inception AI | — | never | 📧 Email | [Получить →](https://inceptionai.ai) |
| GMI Cloud | — | never | 📧 Email | [Получить →](https://console.gmicloud.ai) |
| NCS AI | — | never | 📧 Email | [Получить →](https://www.ncs.co) |
| Sakana AI | — | never | 📧 Email | [Получить →](https://console.sakana.ai) |
| [Preferred Networks](https://www.freellm.site/ru/providers/preferred_networks/?utm_source=github&utm_medium=readme) | — | 1 month | 📧 Email | [Получить →](https://plamo.preferredai.jp/api) |
| Fujitsu Kozuchi | — | never | 📧 Email | [Получить →](https://www.fujitsu.com/global/services/business-services/kozuchi) |
| NTT DATA AI | — | never | 📧 Email | [Получить →](https://www.nttdata.com/global/en/) |
| NEC Generative AI | — | never | 📧 Email | [Получить →](https://www.nec.com) |
| Rakuten AI | — | never | 📧 Email | [Получить →](https://global.rakuten.com/corp/) |

<!-- END_CREDITS -->

<!-- BEGIN_REGIONAL -->

---

### 🌍 Региональные поставщики

<details>
<summary><strong>🇨🇳 Китай (14)</strong></summary>

| Поставщик | Карта? | Бесплатно | Получить ключ |
|---|---|---|---|
| [ModelScope](https://www.freellm.site/ru/providers/modelscope/?utm_source=github&utm_medium=readme) | 📧 Email | Бесплатный уровень | [Получить →](https://modelscope.cn/my/myaccesstoken) |
| [Zhipu AI](https://www.freellm.site/ru/providers/zhipu_ai/?utm_source=github&utm_medium=readme) | ✅ Нет | Бесплатный уровень | [Получить →](https://bigmodel.cn) |
| [Alibaba DashScope](https://www.freellm.site/ru/providers/alibaba_dashscope/?utm_source=github&utm_medium=readme) | ✅ Нет | Кредиты · 90 days | [Получить →](https://bailian.console.aliyun.com) |
| [Alibaba Model Studio](https://www.freellm.site/ru/providers/alibaba_model_studio/?utm_source=github&utm_medium=readme) | 📧 Email | Кредиты · 90 days | [Получить →](https://modelstudio.console.alibabacloud.com) |
| [Baichuan AI](https://www.freellm.site/ru/providers/baichuan/?utm_source=github&utm_medium=readme) | 📧 Email | $11 · 3 months | [Получить →](https://platform.baichuan-ai.com) |
| [Baidu ERNIE](https://www.freellm.site/ru/providers/baidu_ernie/?utm_source=github&utm_medium=readme) | 📧 Email | Кредиты · 3 months | [Получить →](https://console.bce.baidu.com/qianfan) |
| [Tencent Hunyuan](https://www.freellm.site/ru/providers/tencent_hunyuan/?utm_source=github&utm_medium=readme) | 📧 Email | Кредиты · 1 year | [Получить →](https://console.cloud.tencent.com/hunyuan) |
| [SenseNova](https://www.freellm.site/ru/providers/sensenova/?utm_source=github&utm_medium=readme) | 📱 Телефон | Бесплатный уровень | [Получить →](https://platform.sensenova.cn/login) |
| [SiliconFlow (CN)](https://www.freellm.site/ru/providers/siliconflow_cn/?utm_source=github&utm_medium=readme) | 📧 Email | Бесплатный уровень | [Получить →](https://siliconflow.cn) |
| [StepFun](https://www.freellm.site/ru/providers/stepfun/?utm_source=github&utm_medium=readme) | 📧 Email | Кредиты · never | [Получить →](https://platform.stepfun.com) |
| [iFlytek Spark](https://www.freellm.site/ru/providers/iflytek_spark/?utm_source=github&utm_medium=readme) | 📧 Email | Бесплатный уровень | [Получить →](https://console.xfyun.cn/services/cbm) |
| Huawei Cloud Pangu | 📧 Email | Кредиты · never | [Получить →](https://www.huaweicloud.com) |
| MiniMax | 📧 Email | Кредиты · never | [Получить →](https://platform.minimax.io) |
| Volcengine Ark | 📧 Email | Кредиты | [Получить →](https://console.volcengine.com/ark) |

</details>

<details>
<summary><strong>🇮🇳 Индия (8)</strong></summary>

| Поставщик | Карта? | Бесплатно | Получить ключ |
|---|---|---|---|
| [Sarvam AI](https://www.freellm.site/ru/providers/sarvam_ai/?utm_source=github&utm_medium=readme) | 📧 Email | $1.1 · never | [Получить →](https://dashboard.sarvam.ai) |
| AI4Bharat | ✅ Нет | Бесплатный уровень | [Получить →](https://ai4bharat.iitm.ac.in) |
| BharatGen | ✅ Нет | Бесплатный уровень | [Получить →](https://bharatgen.com) |
| CoRover BharatGPT | 📧 Email | Кредиты · never | [Получить →](https://corover.ai) |
| Gnani.ai | 📧 Email | Кредиты · never | [Получить →](https://gnani.ai) |
| Krutrim AI | 📧 Email | Кредиты · never | [Получить →](https://www.olakrutrim.com) |
| Neysa AI | 📧 Email | Кредиты · never | [Получить →](https://neysa.ai) |
| Soket AI | 📧 Email | Кредиты · never | [Получить →](https://soket.ai) |

</details>

<details>
<summary><strong>🇪🇺 Европа (7)</strong></summary>

| Поставщик | Карта? | Бесплатно | Получить ключ |
|---|---|---|---|
| [OVHcloud AI Endpoints](https://www.freellm.site/ru/providers/ovhcloud_ai/?utm_source=github&utm_medium=readme) | ✅ Нет | Бесплатный уровень | [Получить →](https://endpoints.ai.cloud.ovh.net) |
| [Scaleway AI](https://www.freellm.site/ru/providers/scaleway_ai/?utm_source=github&utm_medium=readme) | 💳 Да | Кредиты · never | [Получить →](https://console.scaleway.com/generative-api/models) |
| [ElevenLabs](https://www.freellm.site/ru/providers/elevenlabs/?utm_source=github&utm_medium=readme) | ✅ Нет | Бесплатный уровень | [Получить →](https://elevenlabs.io/app/sign-up) |
| [Stability AI](https://www.freellm.site/ru/providers/stability_ai/?utm_source=github&utm_medium=readme) | ✅ Нет | $0.25 · never | [Получить →](https://platform.stability.ai) |
| DeepL API | ✅ Нет | Бесплатный уровень | [Получить →](https://developers.deepl.com) |
| H Company | 📧 Email | Бесплатный уровень | [Получить →](https://portal.hcompany.ai) |
| LightOn | 📧 Email | Кредиты · never | [Получить →](https://lighton.ai/pricing) |

</details>

<details>
<summary><strong>🇯🇵 Япония (6)</strong></summary>

| Поставщик | Карта? | Бесплатно | Получить ключ |
|---|---|---|---|
| [Preferred Networks](https://www.freellm.site/ru/providers/preferred_networks/?utm_source=github&utm_medium=readme) | 📧 Email | Кредиты · 1 month | [Получить →](https://plamo.preferredai.jp/api) |
| Fujitsu Kozuchi | 📧 Email | Кредиты · never | [Получить →](https://www.fujitsu.com/global/services/business-services/kozuchi) |
| NEC Generative AI | 📧 Email | Кредиты · never | [Получить →](https://www.nec.com) |
| NTT DATA AI | 📧 Email | Кредиты · never | [Получить →](https://www.nttdata.com/global/en/) |
| Rakuten AI | 📧 Email | Кредиты · never | [Получить →](https://global.rakuten.com/corp/) |
| Sakana AI | 📧 Email | Кредиты · never | [Получить →](https://console.sakana.ai) |

</details>

<details>
<summary><strong>🇰🇷 Корея (5)</strong></summary>

| Поставщик | Карта? | Бесплатно | Получить ключ |
|---|---|---|---|
| [Upstage AI](https://www.freellm.site/ru/providers/upstage_ai/?utm_source=github&utm_medium=readme) | ✅ Нет | $10 · never | [Получить →](https://console.upstage.ai) |
| [Naver HyperCLOVA X](https://www.freellm.site/ru/providers/naver_hyperclova/?utm_source=github&utm_medium=readme) | 📧 Email | Кредиты · never | [Получить →](https://clovastudio.ncloud.com) |
| LG EXAONE | 📧 Email | Кредиты · never | [Получить →](https://www.lgresearch.ai) |
| SK Telecom A.X | 📧 Email | Кредиты · never | [Получить →](https://www.sktelecom.com) |
| Wrtn Technologies | ✅ Нет | Бесплатный уровень | [Получить →](https://wrtn.ai) |

</details>

<details>
<summary><strong>🇸🇬 Юго-Восточная Азия (3)</strong></summary>

| Поставщик | Карта? | Бесплатно | Получить ключ |
|---|---|---|---|
| [AI Singapore (SEA-LION)](https://www.freellm.site/ru/providers/ai_singapore/?utm_source=github&utm_medium=readme) | 📧 Email | Бесплатный уровень | [Получить →](https://playground.sea-lion.ai) |
| GMI Cloud | 📧 Email | Кредиты · never | [Получить →](https://console.gmicloud.ai) |
| NCS AI | 📧 Email | Кредиты · never | [Получить →](https://www.ncs.co) |

</details>

<details>
<summary><strong>🇦🇪 Ближний Восток (2)</strong></summary>

| Поставщик | Карта? | Бесплатно | Получить ключ |
|---|---|---|---|
| Falcon (TII) | ✅ Нет | Бесплатный уровень | [Получить →](https://falconllm.tii.ae) |
| Inception AI | 📧 Email | Кредиты · never | [Получить →](https://inceptionai.ai) |

</details>


<!-- END_REGIONAL -->

---

<!-- BEGIN_GUIDES -->
## 📚 Руководства

- [Best Free LLM APIs in 2026: No Credit Card Required](https://www.freellm.site/blog/best-free-llm-apis-2026/?utm_source=github&utm_medium=readme): The best free LLM APIs in 2026, checked against official docs: Gemini, Groq, OpenRouter and 6 more. Real limits, no credit card, OpenAI-compatible.
- [How to Get a Free LLM API Key (No Credit Card) in 2026](https://www.freellm.site/blog/how-to-get-free-llm-api-key-no-credit-card/?utm_source=github&utm_medium=readme): Get a free LLM API key with no credit card in under 2 minutes. Step-by-step setup for Groq, Google Gemini, Mistral, Cohere, Cloudflare and OpenRouter.
- [Free LLM API Rate Limits Compared (2026)](https://www.freellm.site/blog/free-llm-api-rate-limits-compared/?utm_source=github&utm_medium=readme): Compare verified free LLM API rate limits for 2026: Groq, LLM7, Cohere, OpenRouter, SambaNova and Gemini, with RPM, RPD and TPM caps. No credit card.
- [What Is an OpenAI-Compatible API and How to Use One](https://www.freellm.site/blog/openai-compatible-api-guide/?utm_source=github&utm_medium=readme): What an OpenAI-compatible API is and how to use one: base URL, key and model, with Python, JavaScript and curl code, env vars and common error fixes.
- [Use a Free LLM API in Cursor, Claude Code, or Any AI Tool](https://www.freellm.site/blog/use-free-llm-api-cursor-claude-code/?utm_source=github&utm_medium=readme): Point Cursor, Claude Code, VS Code, and other AI coding tools at a free LLM API. Working setup per tool, including the proxy Claude Code needs.
- [Best Free LLM API for RAG in 2026 (No Credit Card)](https://www.freellm.site/blog/free-llm-api-for-rag-embeddings/?utm_source=github&utm_medium=readme): Build retrieval-augmented generation on a free LLM API. Which providers suit RAG, free embedding models, rate-limit trade-offs, plus a Python starter.
- [Groq API Tutorial: Build AI Apps with Python (Free Tier)](https://www.freellm.site/blog/groq-api-python-tutorial/?utm_source=github&utm_medium=readme): Learn the Groq API in Python: free key, chat completions, streaming, JSON output, tool calling, async requests and rate-limit handling, with runnable code.
- [LiteLLM vs CCProxy: Multi-Provider LLM Gateway Comparison](https://www.freellm.site/blog/multi-provider-llm-gateway-comparison/?utm_source=github&utm_medium=readme): LiteLLM, CCProxy, Claude Code Router, Portkey and OpenRouter compared: what each multi-provider LLM gateway does, licenses, setup commands and which to pick.

<!-- END_GUIDES -->

## 🤝 Вклад в проект

1. **Форкните** этот репозиторий
2. **Отредактируйте** `data/providers.json` согласно [schema](data/schema.md)
3. **Отправьте PR** с кратким описанием

Подробности в [CONTRIBUTING.md](CONTRIBUTING.md).

---

<p align="center">
  <strong>Если это сэкономило вам время — поставьте ⭐ звезду!</strong><br/>
  <a href="https://github.com/khushaljethava/freellm-apis">github.com/khushaljethava/freellm-apis</a>
</p>

---

MIT License · [LICENSE](LICENSE) · © 2026 freellm.site

# AI Infrastructure Lab

Three original, AI-assisted demonstration projects for infrastructure engineers. They use synthetic training examples and generic runbooks only; no client or production data is included.

| Project | Demonstrates |
| --- | --- |
| AI Incident Triage | A simple text classifier using multinomial naïve Bayes on synthetic incident descriptions |
| AI Runbook Assistant | Keyword-based context retrieval and optional local LLM generation with Ollama |
| LLM Infrastructure Monitor | Local model-service availability, latency and installed model inventory |

```mermaid
flowchart LR
  A[Incident description] --> B[ML triage]
  A --> C[Runbook retrieval]
  C --> D[Optional local LLM]
  M[Health probe] --> D
  B --> H[Engineer review]
  D --> H
```

## Run locally

Requires Python 3; the core examples use only the standard library.

```bash
python ai_ops.py triage "DNS resolution timeout"
python ai_ops.py runbook "GPO application"
python -m unittest -v
```

Optional: install and start Ollama locally, choose an already downloaded model and run:

```bash
python ai_ops.py probe
python ai_ops.py runbook "DNS resolution" --model YOUR_LOCAL_MODEL
```

The optional model endpoint is fixed to localhost. Do not send sensitive incident data. Model outputs and classification scores are not operational decisions, calibrated confidence, or production-ready incident handling; an engineer must review them.

## Test status

Seven unit tests passed locally, including offline behavior and mocked model calls. The actual live Ollama service and model quality were not tested.

## Third-party open-source projects for learning

The projects below are external upstream repositories, not original work by Waleed. They have not been copied or forked into this account.

| Project | Relevance | Repository license |
| --- | --- | --- |
| [Ollama](https://github.com/ollama/ollama) | Local model deployment | [MIT](https://github.com/ollama/ollama/blob/main/LICENSE) |
| [vLLM](https://github.com/vllm-project/vllm) | LLM inference infrastructure | [Apache-2.0](https://github.com/vllm-project/vllm/blob/main/LICENSE) |
| [OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector) | Observability pipelines | [Apache-2.0](https://github.com/open-telemetry/opentelemetry-collector/blob/main/LICENSE) |
| [Prometheus](https://github.com/prometheus/prometheus) | Monitoring and metrics | [Apache-2.0](https://github.com/prometheus/prometheus/blob/main/LICENSE) |

The listed licenses cover the upstream repositories; individual model weights and dependencies may have separate terms.

[Ollama API documentation](https://docs.ollama.com/api/openai-chat-completions)

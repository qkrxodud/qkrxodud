<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-dark.svg" width="100%" alt="박태영 · 코징 — Java, Spring, 데이터베이스를 다루는 백엔드 개발자. 또렷, 내용, BTC 레이더를 운영 중입니다.">
</picture>

<p align="center">
  <a href="https://qkrxodud.github.io/tech-blog/"><code>blog</code></a> ·
  <a href="https://url.kr/o8rerj"><code>linkedin</code></a> ·
  <a href="mailto:qkrxodud00@gmail.com"><code>mail</code></a>
</p>

Java와 Spring으로 서비스를 만들고 운영합니다. 데이터베이스·동시성·트랜잭션처럼
겉으로 잘 안 보이는 동작을 테스트와 흐름도로 검증하고, 그 과정을 블로그에 기록합니다.

## SELECTED WORK

| | 프로젝트 | 설명 | 상태 |
|---|---|---|---|
| 01 | **[또렷](https://qkrxodud.github.io/easy-read/)** | 책갈피·형광펜·AI 요약 기록을 브라우저 로컬에 저장하는 Chrome 확장 프로그램. 읽은 것이 사라지지 않게, 데이터는 기기 밖으로 나가지 않게 | `live` · local-first |
| 02 | **[내용](https://naeyong.co.kr)** | 입력 내용을 서버로 전송하지 않고 내용증명·차용증·합의서·위임장·사직서를 완성하는 문서 작성 도구 | `live` · privacy by design |
| 03 | **[BTC 레이더](https://btctiming.co.kr)** | 40개 이상의 시장 지표를 매일 수집·정규화해 0–100 종합 점수로 보여주는 대시보드. 점수의 근거와 한계까지 함께 공개 | `live` · daily data pipeline |
| 04 | **[running](https://github.com/qkrxodud/running)** · **[interview-connect](https://github.com/qkrxodud/interview-connect)** | 진행 중 프로젝트 — 각각 무엇을 해결하는지 한 줄 설명을 여기에 적어 주세요 | `building` |

## DEEP DIVES

주제 하나를 잡으면 연재로 끝까지 파고듭니다. 전체 기록은 [코징의 개발탐방](https://qkrxodud.github.io/tech-blog/)에 있습니다.

| 연재 | 내용 | 편수 |
|---|---|---|
| [Kafka 챌린지](https://qkrxodud.github.io/tech-blog/posts/kafka-what-is/) | 카프카가 왜 태어났는지부터 쓰면 좋은 경우와 쓰지 말아야 할 경우까지 | 16편 |
| [GC 챌린지](https://qkrxodud.github.io/tech-blog/posts/gc-os-basics/) | OS 기초부터 JVM 실행, 클래스 로딩, GC 내부 동작까지 | 15편 |
| [결제 시스템 챌린지](https://qkrxodud.github.io/tech-blog/posts/payment-state-machine/) | 단일 서버 결제에서 멱등성, 동시성, Outbox·Saga, 대사까지 구조를 키워 가는 기록 | 12편 |
| [Elasticsearch 적용기](https://qkrxodud.github.io/tech-blog/posts/es-intro/) | 대량 거래 데이터에서 RDBMS 인덱스의 한계를 만나 역인덱스로 넘어간 과정 | 10편 |
| [인프라 흐름 공부](https://qkrxodud.github.io/tech-blog/posts/infra-flow-docker/) | Docker, Kafka, Kubernetes, Nginx, CI/CD를 요청과 데이터의 흐름으로 따라가기 | 6편 |
| [AI로 개발하는 방식](https://qkrxodud.github.io/tech-blog/posts/ai-dev-setup-tools/) | Claude로 개발하고 GPT로 리뷰하며, 세션을 나눠 역할을 주는 지금의 개발 방식 | 3편 |

그 밖에 Spring 트랜잭션·세션, MySQL 인덱스·격리 수준·MVCC·분산락, 데드락과 동시성 문제를
실무에서 만난 사례 중심으로 정리하고 있습니다.

## HOW I WORK

- 개발은 Claude, 리뷰는 독립적인 모델인 GPT로 나눠 자기 결과물을 후하게 평가하지 않게 합니다.
- 여러 에이전트 세션에 역할을 나눠 병렬로 진행하되, 파일 하나에는 편집자 하나만 둡니다.
- 화면은 직접 띄워 확인하고, 커밋과 push는 사람이 판단한 뒤에 남깁니다.
- 설계 선택은 무엇을 비교했고 무엇을 포기했는지까지 기록합니다.

---

<sub>Java · Spring · MySQL · Kafka · Elasticsearch · Docker</sub>

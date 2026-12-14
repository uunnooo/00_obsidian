---
id: "python_code_agent_rule"
title: "PYTHON_CODE_AGENT 마스터 룰북"
type: rule
category_main: 시스템
category_sub: 에이전트_헌장
date: 2026-10-18
status: 상시운용
tags:
  - 룰북
  - 파이썬
  - 에이전트
  - 코딩표준
aliases:
  - "PYTHON_CODE_AGENT"
  - "PYTHON_CODE_AGENT.md"
  - "Gemini_Python_코드_생성_규칙"
---

# 🧭 unoUtil 파이썬 코드 품질 및 개발 표준 마스터 규칙 (PYTHON_CODE_AGENT.md)

이 문서는 `unoUtil`을 비롯하여 사용자가 개발하는 모든 파이썬 프로젝트에서 코드 작성, 수정, 리팩토링 및 로컬 문서화 작업을 수행할 때 AI 에이전트(Gemini-CLI, agy 등)가 반드시 준수해야 하는 최상위 공통 엔지니어링 표준 법률입니다.

---

---

## 0. 🏷️ 핵심 용어 정의 (Terminology SSOT)

본 규칙과 사용자의 대화에서 **"대시보드(Dashboard)"**라는 용어는 맥락에 따라 다음 두 가지로 명격히 분리하여 해석해야 합니다. 에이전트는 두 개념을 절대 혼동해서는 안 됩니다.

1. **"볼트 대시보드 (Vault Dashboard / MOC)"**:
   * **정의**: 옵시디언 볼트 내부에 저장되는 마크다운(`*.md`) 문서.
   * **역할**: 프로젝트 진행 현황, 버전 이력(Changelog 타임테이블), 도메인 지식 MOC(Map of Content)를 1화면으로 조망하는 **문서형 대시보드**입니다.
   * **예시 파일**: `00_unoUtil_모듈개발_대시보드.md`, `00_제동가속_대시보드.md` 등.
   * **행동 지침**: "버전을 올려달라", "대시보드에 기록해라"라는 지시를 받으면 **반드시 이 마크다운 문서**를 수정해야 합니다.

2. **"웹 대시보드 (Streamlit Web Dashboard)"**:
   * **정의**: 파이썬 코드(`*.py`)로 작성된 Streamlit 인터랙티브 웹 애플리케이션 소프트웨어.
   * **역할**: 연구원들이 브라우저로 접속하여 실차 계측 데이터를 분석하고, 차트를 그리고, 병합하는 실제 **파이썬 구동 소프트웨어**입니다.
   * **예시 파일**: `unoUtil/dashboard/theme.py`, `dashboard_app.py`, `tab_load.py` 등.
   * **행동 지침**: "대시보드 테마를 바꿔라", "대시보드 UI가 이상하다"라는 지시를 받으면 **파이썬 소스 코드(.py)**를 디버깅하고 수정해야 합니다.

## 1. 🛡️ 핵심 엔지니어링 5대 원칙

1. **치명적 에러 무관용 (Zero Fatal Errors)**: 문법 에러, 런타임 예외, 미해제 파일 스트림(파일 락킹), 직렬화/역직렬화 실패는 발견 즉시 수정합니다.
2. **리포트 우선 승인 (Report-First Approval)**: 구조 변경 및 대규모 리팩토링 착수 전, 반드시 [점검 레포트]를 작성하여 사용자 승인을 득한 후 수정에 들어갑니다.
3. **극강의 닥스트링 및 타입 힌팅 표준**:
   * 모든 공개 함수/클래스에 Type Hinting(PEP 484)과 Google Style Docstring을 100% 기술합니다.
   * **`Args` 섹션에 `**kwargs`가 구버전의 어떤 레거시 헝가리안 인자(예: `df_input`, `str_col` 등)를 흡수하여 내부 변수로 포워딩하는지 반드시 상세 설명합니다.**
   * **`Examples` 섹션에 사용법을 직관적으로 복사해서 즉시 리마인드할 수 있는 예제 코드 블록(`>>>` doctest 스타일)을 필수로 기재합니다.**
4. **다변화 자가 구동 예제 (# region 구획)**:
   * 파일 하단에 외부 의존성(외부 파일, 데이터베이스) 없이 즉시 단독 구동 가능한 Mock 데이터 기반 검증 스위트를 구성합니다.
   * **단순 성공 케이스뿐만 아니라, 다양한 키워드 인자 조건, 입력 파라미터 변경 환경, 다형성 save 경로 분기 등 '최소 3개 이상의 다변화된 시나리오'를 예제 함수 형태로 구현하여 자가 구동하도록 만듭니다.**
5. **시각화 무중단(Non-blocking) 원칙**: Matplotlib 시각화 시 `plt.show()` 호출을 전면 금지하며, `plt.savefig()` 후 `plt.close(fig)` 처리합니다.
6. **진행률 바 터미널 렌더링 무결화 원칙**: 터미널 가로폭 초과로 인한 줄바꿈 잔상 오동작을 원천 방어하기 위해 프로그레스 바 출력 시 자동 개행 방지 시퀀스(\033[?7l, \033[?7h)를 적용하고, 전각 문자 비주얼 너비 계산 및 색상 누출 방지(STR_CLR_END 강제 추가) 표준을 의무 적용합니다.

---

## 2. 🛑 시각화 무중단 및 `save` 다형성 처리 표준

### 2.1. Non-blocking 시각화 아키텍처
배치 데이터 파이프라인과 백그라운드 태스크가 멈추는 현상(Hang)을 차단하기 위해, 모든 시각화 함수는 **"파일 저장 (`savefig`) → 메모리 해제 (`close`) → Figure 객체 반환"** 패턴을 의무화합니다.

### 2.2. 다형성(Polymorphism) `save` 파라미터 제어
모든 시각화 및 데이터 저장 인자인 `save`는 `Union[bool, str, Path]` 다형성을 수용하며, 아래 템플릿에 맞추어 완벽하게 분기 처리합니다:
1. `save = False` 또는 `None`: 파일 저장 프로세스 생략.
2. `save = True`: 미리 지정된 사내 디폴트 폴더에 디폴트 파일명으로 자동 저장.
3. `save = 디렉토리 경로 (str/Path)`: 해당 디렉토리 폴더 내부에 디폴트 파일명으로 저장.
4. `save = 파일 경로 (str/Path)`: 지정된 전체 경로 및 파일명 그대로 저장.

---

## 3. 🔤 초정밀 5대 네이밍 헌장 (Naming Conventions)

### 3.1. 표준 명명 체계
* **모듈 / 파일명**: `snake_case` (소문자+언더바) 조합 (예: `vt_acc_brk.py`)
* **클래스명**: `PascalCase` 조합 (예: `VTAccBrk`, `FileDataReader`)
* **함수명**: `snake_case` 조합이며, 반드시 아래 **8대 표준 동사 접두사** 중 하나로 시작합니다.
  1. `load_`: 파일 또는 외부 DB에서 단순히 로드할 때 (`load_plm()`)
  2. `read_`: 이기종 계측 장비 파일을 파싱하여 읽을 때 (`read_data_file()`)
  3. `save_`: 메모리 내 결과물을 물리 디스크에 영구 저장할 때 (`save_as_custom_excel()`)
  4. `calc_`: 물리적/수학적 알고리즘으로 수치/통계 지표를 계산할 때 (`calc_performance()`)
  5. `get_`: 객체 내부의 속성값, 요약 통계를 단순 조회할 때 (`get_statistics_df()`)
  6. `find_`: 시계열 데이터 내에서 특정 이벤트, 트리거 구간을 탐색할 때 (`find_reference_tire()`)
  7. `plot_`: 차트 및 리포트 시각화 객체를 생성할 때 (`plot_braking_profile()`, 반드시 `return fig, ax`)
  8. `set_`: 인스턴스의 설정값, 옵션을 지정할 때 (`set_cursor_mode()`)
* **🚨 클래스 역할 내포 시 메서드 접두사 중복 방지 원칙 (No Redundant Prefix Law)**:
  - `Plotter`, `PlotterTire`, `PlotterProject`, `Reader`, `Writer` 등 **클래스명 자체에 이미 특정 행위나 역할(동사적 의미)이 명확히 담겨 있는 경우, 내부 메서드에 동일한 동작 접두사(`plot_`, `read_`, `save_` 등)를 강제로 덧붙이지 않습니다.**
  - **사유**: `plotter.plot_accbrk()`, `plotter.plot_compare_braking()` 처럼 호출하면 클래스명과 메서드명이 불필요하게 중복되어(`plotter.plot_...`) 객체지향적 문맥(Context)에서 매우 부자연스럽고 가독성을 해칩니다.
  - **적용 기준**:
    - 시각화 전담 클래스(`PlotterTire`, `PlotterProject` 등) 내부 메서드는 `plotter.accbrk()`, `plotter.acceleration()`, `plotter.compare_braking()` 처럼 **대상(목적어) 또는 차별화된 세부 행위만 명료하게 기술**합니다.
    - 분석 전담 클래스(`AnAcceleration`, `AnResponse` 등) 내부 메서드는 `analysis()` 또는 `run()` 등 도메인 고유의 자연스러운 호출 규격을 유지합니다.
  - **8대 동사 접두사 의무 대상**: 일반 모듈 레벨 전역 함수(예: `calc_mfdd()`, `find_reference_tire()`) 및 다목적 서비스 클래스(예: `VehicleDynamic.align_coordinate()`, `VehicleDynamic.calc_side_slip_angle()`)에서는 8대 표준 동사를 엄격히 준수합니다.
* **입력 인자(Parameters)**: 헝가리안 표기법을 완전히 배제하고 직관적인 단어형 소문자 인자 사용. (예: `data`, `target_col`, `print_log=True`, `plot=False`, `save=True`, `close=True`)
* **내부 변수(Internal Variables)**: 사내 공통 도메인 변수 사전 단어로 통일. (예: `data`, `work_data`, `result`, `fig`, `ax`)

### 3.2. 레거시 파라미터 흡수 (`**kwargs` Absorption Pattern)
구버전 스크립트와의 호환성을 위해 함수 내부 상단에 `**kwargs` 자동 매핑 블록을 반드시 구현합니다:
```python
# 구버전 df_input, flag_print 인수 자동 흡수 예시
if data is None and "df_input" in kwargs:
    data = kwargs["df_input"]
if "flag_print" in kwargs:
    print_log = kwargs["flag_print"]
```

---

## 4. 🏗️ 파이썬 파일의 5단계 표준 아키텍처 및 자가 구동 템플릿

모든 모듈 파일은 예외 없이 다음 5단계 구조로 작성됩니다.

```python
# 1단계: 모듈 헤더 & 메타데이터 (Module-level Docstring)
"""
Module: vt_acc_brk_project
Description: 실차 가감속 시험 데이터를 취합하고 선형 보정을 수행합니다.
Date: YYYY-MM-DD
"""

# 2단계: 임포트 영역 (PEP 8 순서 정렬 및 unoUtil 최우선 재사용)
import os
from pathlib import Path
from typing import Optional, Union, Tuple, Any
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from unoUtil.logger import LOGGER                       # 사내 표준 로거 재사용
from unoUtil.graphics.plotters import format_fig        # 시각화 스타일 재사용

# 3단계: 전역 상수 및 설정
DEFAULT_SAVE_DIR = Path("D:/00_obsidian/_attachments/10_회사_업무")

# 4단계: 핵심 비즈니스 로직 (Core Classes & Functions)
def calc_something(data: pd.DataFrame, **kwargs) -> pd.DataFrame:
    # (핵심 비즈니스 로직 구현 및 kwargs 흡수...)
    pass

# 5단계: # region 자가 구동 및 다변화 검증 스위트 (Multi-case Test Suite)
# region Test Suite
if __name__ == "__main__":
    LOGGER.info("🚀 모듈 자가 구동 다변화 테스트를 시작합니다.")
    
    # 공통 Mock 데이터 세팅
    mock_df = pd.DataFrame({"Velocity": np.linspace(100, 0, 100)})
    
    # [시나리오 1] 기본 호출 및 콘솔 출력 검증
    LOGGER.info("--- [시나리오 1] 기본 성능 계산 및 로그 출력 검증 ---")
    res_1 = calc_something(data=mock_df)
    
    # [시나리오 2] 시각화 및 디폴트 자동 저장(save=True) 검증
    LOGGER.info("--- [시나리오 2] 시각화 및 디폴트 폴더 자동 저장 검증 ---")
    res_2 = calc_something(data=mock_df, plot=True, save=True, close=True)
    
    # [시나리오 3] 커스텀 파일 저장 및 구버전 레거시 인자(kwargs) 흡수 검증
    LOGGER.info("--- [시나리오 3] 커스텀 저장 경로 및 레거시 인자 호환 검증 ---")
    custom_path = Path("./test_output/custom_chart.png")
    res_3 = calc_something(df_input=mock_df, plot=True, save=custom_path, close=True)
    
    LOGGER.info("✅ 모든 다변화 시나리오 자가 구동 테스트 완료! (Code 0)")
# endregion
```

---

## 📚 5. 문서화 및 완료 후 배치 동기화(Batch Sync) 표준

### 5.1. 🏛️ 대시보드 볼트 단독 관리 및 매뉴얼 미러링 헌장 (Vault-Only Dashboard Law)
1. **대시보드 및 버전/작업 이력 관리 (`00_*_대시보드.md`, Changelog)의 볼트 단독 관리 (Vault-Only SSOT)**:
   * 각 도메인 대시보드(`00_*_대시보드.md`) 및 최상위 프로젝트 대시보드(`00_unoUtil_모듈개발_대시보드.md`)는 **오직 옵시디언 볼트(`D:\00_obsidian\02_Projects\회사_업무\20_unoUtil_모듈개발\...`)에서만 생성, 갱신, 관리**합니다.
   * **사유 (크로스 디바이스 동기화)**: 사용자가 여러 대의 컴퓨터(회사 데스크톱, 노트북, 외부 작업 PC 등)를 이동하며 작업을 수행할 때, **옵시디언 볼트가 실시간 클라우드 동기화망을 통해 항상 단일 최신 상태를 유지**합니다. 만약 소스 코드 폴더(`unoUtil/`) 내부에 대시보드와 버전 이력이 존재하면, 컴퓨터 간 Git 커밋/풀 시점 불일치로 인해 버전 이력이 역전되거나 충돌(conflict)이 발생하므로 이를 원천 차단합니다.
   * **파이썬 모듈 폴더(`unoUtil/`) 내 대시보드 생성 절대 금지**: 소스 코드 디렉토리 내부에는 어떠한 `00_*_대시보드.md`도 생성하거나 복사해 두지 않습니다.
2. **수정 이력, 작업 현황, 버전 관리의 볼트 단일 기준 불변 원칙 (Vault Master Baseline Law)**:
   * **수정 이력(Changelog), 작업 진행 현황(Status), 공식 버전(Version Tag)의 절대적인 단일 판정 기준(SSOT)은 오직 옵시디언 볼트**입니다.
   * "현재 모듈이 몇 버전이고 어디까지 개발되었는가?"는 소스 코드 주석이나 로컬 파일 타임스탬프가 아닌, **오직 볼트 내 대시보드 상단의 `Changelog 타임테이블`에 적힌 기록만을 진실로 인정**합니다.
   * 에이전트는 작업 착수 시 가장 먼저 볼트의 대시보드를 읽어 현재 버전과 히스토리를 파악해야 하며, 작업 완료 시 버전 승격(v2.x $\rightarrow$ v3.x)과 세부 내역 기록 역시 볼트 대시보드에 최우선적으로 단독 기록합니다.
3. **파이썬 모듈 폴더의 파일 구성**:
   * 파이썬 모듈 폴더에는 순수 파이썬 코드(`*.py`)와 함수/클래스 단위의 **1:1 기술 매뉴얼(`xxx.md`)만** 보관합니다.
4. **개별 코드 매뉴얼 격리 보존 원칙 (Code Manual Isolation Law)**:
   * 개별 모듈/클래스 단위의 1:1 기술 매뉴얼(`xxx.md`)은 **코드 저장소(`unoUtil/`) 내부에서 소스 코드와 함께 단일 관리(SSOT)**합니다.
   * **옵시디언 볼트로 개별 1:1 매뉴얼을 복사/미러링하는 행위를 원천 금지**합니다. (옵시디언 볼트 오염 방지 및 이중 유지보수 부채 제거)
   * 옵시디언 볼트에는 오직 전체 시스템 아키텍처, 버전 이력(Changelog)을 총괄하는 **단일 마스터 대시보드(`00_*_대시보드.md`)**, **모듈 도메인 사전(`[모듈명]_사전.md`)**, **핵심 도메인 공학 지식(`04_Resources/`)**, **종합 기술 분석 보고서**만 보관합니다.
5. **모듈 도메인 지식 사전 볼트 의무화 원칙 (Module Domain Dictionary Law)**:
   * 소스 코드 폴더 내부의 1:1 API 기술 매뉴얼(`xxx.md`)과 달리, 옵시디언 볼트의 전용 서브폴더(**`02_Projects/회사_업무/20_unoUtil_모듈개발/10_도메인_지식_사전/`**)에는 각 도메인 모듈의 설계 철학, 아키텍처, 데이터 파이프라인, 실무 종합 워크플로우를 집대성한 **`[모듈명]_사전.md`** 문서를 의무적으로 작성하고 최신화합니다.
   * **배경 지식의 원자화 및 링크 연동 (Knowledge Atomization)**: `[모듈명]_사전.md` 작성 시 등장하는 물리/수학 공식, 알고리즘, 공학 이론 등 독립적으로 재사용 가능한 지식은 볼트의 `04_Resources` 하위에 별도의 지식 노트로 분리 생성하고, 사전 문서에서는 위키링크(`[[...]]`)로 연결합니다. 이미 존재하는 리소스가 있다면 적극적으로 검색하여 연결합니다.
   * **향후 모듈 개발 시 필수 적용 (Mandatory for Future Modules)**: 앞으로 새롭게 개발되거나 대대적으로 개편되는 모든 unoUtil 도메인 모듈은 소스 코드 매뉴얼 작성과 병행하여 반드시 볼트 내 `10_도메인_지식_사전/[모듈명]_사전.md`를 템플릿(`_System/Templates/💻 unoUtil_모듈_사전_템플릿.md`)에 따라 작성/갱신해야 합니다.
   * **위키 업데이트 시 도메인 사전 상시 동기화 원칙 (Living Dictionary Sync Law)**:
     - 위키 업데이트(`Wiki Update`) 작업 시, 에이전트는 대시보드 Changelog 타임테이블 기록뿐만 아니라, **작업 대상 모듈과 1:1로 매칭되는 `10_도메인_지식_사전/[모듈명]_사전.md` 문서를 반드시 확인하고 최신 코드로 동기화(Upsert)**해야 합니다.
     - 코드 리팩토링, 신규 추가/변경된 핵심 엔진 및 클래스, 개편된 시스템 아키텍처 및 파이프라인 흐름, 새롭게 정립된 데이터 입출력 표준 규격을 해당 사전 본문의 다이어그램, 아키텍처 및 클래스 명세 섹션에 직접 대조하여 실시간 반영합니다.

6. **순수 1:1 코드 기술 매뉴얼 작성 헌장 (Pure Code Manual Law)**:
   * **옵시디언 전용 문법 및 연계 원천 배제**: 소스 코드 저장소(`unoUtil/`) 내의 1:1 기술 매뉴얼(`xxx.md`)에는 옵시디언 위키링크(`[[문서명]]`), 볼트 대시보드 파일명(`00_*_대시보드.md`), 볼트 고유 번호 체계(`20_...`)를 절대 기재하지 않습니다. 오직 어디서나 렌더링 가능한 **표준 GFM(GitHub Flavored Markdown)** 형식만 사용합니다.
   * **패키지 내부 상대경로 링크 원칙**: 다른 모듈 매뉴얼을 참조할 때는 오직 상대 경로 마크다운 링크(`[VBBReader 매뉴얼](./vbbTopython/VBBReader.md)`)만 허용합니다.
   * **키워드 인자(`**kwargs`) 위임 추적 및 전수 명세 의무화**: `__init__` 등 최상위 진입점이 `**kwargs`를 받아 내부로 넘길 경우, 인자를 최종 소비하는 내부 메서드/서브파서까지 코드를 끝까지 추적하여 모든 유효 키워드 인자를 표(Table)로 전수 명세합니다.
   * **2-Track 실전 예제 구현 의무화**:
     1) **Track 1 (인자별 전수 예제)**: 모든 키워드 인자에 대해 허용 값 형태별 단독 코드와 데이터 변화(Before/After)를 빠짐없이 기재합니다.
     2) **Track 2 (실무 조합 케이스)**: 골든 기본값, 순수 원본, 수동 오버라이드, 침묵 배치 등 실무 시나리오별 즉시 실행 가능한 완성형 코드를 제공합니다.
   * **전담 집행 스킬**: 본 작성 규격은 전역 전문 스킬인 **`code-manual-writer` (`D:\00_obsidian\.agents\skills\code-manual-writer\SKILL.md`)**에 의해 표준 집행됩니다.


---

### 5.3. 종합 개발 보고서(Engineering Report) 작성 표준
1. **정형화된 세부 작업 기록**:
   - 코드 1:1 매뉴얼이나 대시보드 Changelog 기록 외에, 복합적인 기능 구현, 구조적 리팩토링, 결함 원인 분석 및 해결 등 **'지식화되지 않은 상세 엔지니어링 작업 내용'**은 반드시 **'종합 개발 보고서'**로
     기록하여 프로젝트 히스토리를 누적합니다.
   - 보고서는 옵시디언 볼트의 `02_Projects` 내 해당 도메인 프로젝트 폴더에 저장하는 것을 원칙으로 합니다.
2. **파일명 명명 규칙**:
   - `YYYY-MM-DD_v[버전번호]_[도메인/작업명]_종합개발보고서.md`
   - 예: `2026-11-16_v4.21_가감속_대시보드_SSOT_단일화_안정화_종합보고서.md`
3. **표준 보고서 템플릿 구조**:
   - 모든 보고서는 다음 구조를 필수 준수하여 옵시디언 볼트 내 해당 도메인 프로젝트 폴더에 저장합니다:
     - **Frontmatter**: id, title, type(report), category, date, status, tags 등 메타데이터 포함.
     - **Header**: 문서 식별자(DOC-...), 관련 모듈, 작성일, 상태.
     - **Executive Summary**: 5대 핵심 결함 및 해결 요약.
     - **1. 배경 및 문제점**: 번호를 매겨 상세 기술.
     - **2. 핵심 엔지니어링 해결 조치**: 구체적 기술 해결 방안(SSOT 적용, 코드 리팩토링, 아키텍처 개선 등) 상세 기술.
     - **3. 검증 결과**: 기술적 검증 실측 데이터 포함.
     - **4. 관련 연계 문서**: 볼트 내 MOC 및 도메인 지식 사전으로 위키링크 연결.


---

## 6. 🎯 unoUtil v2 개발 및 하위 호환성 단일 기준 불변 원칙 (Single Baseline Law)

1. **호환성의 기준은 오직 'v1 (구버전 오리지널 레거시)'이다**:
   * 하위 호환성(Backward Compatibility)은 오직 사내에서 실제로 배포/운영되던 v1 오리지널 레거시 코드(`unoUtil.vehicleTest.*`, `_AnalysisTestData_`, `_HndlTest_`, `_TEST_INFOR_RES_` 등)만을 대상으로 보장합니다.
2. **v2 과도기적 미완성 코드의 레거시 취급 원천 금지**:
   * 현재 진행 중인 작업은 "아직 완성되지 않은 v2를 정식 표준 규격으로 마무리(Finalize)하는 작업"입니다.
   * v2를 개발/리팩토링하는 과정에서 임시로 생성되었거나 표준에 맞지 않던 과도기적 중간 명칭, 파라미터, 임시 파일들을 '보존해야 할 레거시'로 착각하여 불필요한 별칭(Alias), 브릿지 파일, 중복 래퍼를 계속 덧붙이는 행위를 엄격히 금지합니다. (작업의 무한 증식 방지)
3. **직교적이고 깔끔한 v2 단일 표준 완성**:
   * v2 내부의 모든 모듈, 클래스, 메서드, 파라미터는 본 규격(PascalCase, 8대 표준 동사, 비차단 시각화, 도메인 표준 변수명)에 맞추어 단일 진실 공급원(SSOT) 형태로 깨끗하고 직교적으로 정비합니다.

---

## 7. 🖥️ 대시보드 수정 및 모듈화 거버넌스 헌장 (Dashboard Modularity & Anti-Ad-hoc Law)

본 헌장은 웹 대시보드(`unoUtil.dashboard`, `acc_brk`, `hydroplaning`, `circuit` 등)를 수정하거나 기능을 추가할 때, 즉흥적인 우회 코드나 또 다른 하드코딩으로 시스템 아키텍처를 훼손하는 행위를 원천 방지하기 위한 절대 불변의 거버넌스 법률입니다.

### 7.1. 임시 우회 상태 변수 및 애드혹(Ad-hoc) 파이프라인 생성 원천 금지 (No Ad-hoc Pipeline Law)
1. **기존 공통 모듈 라이프사이클 최우선 존중**:
   * 이미 완성된 공통 모듈(`tab_load.py`, `components.py`, `theme.py` 등)의 동작을 수정할 때, 발생한 문제를 임시로 때우기 위해 새로운 세션 상태 변수(`_pending_...`)나 독자적인 분기, 우회 파이프라인을 즉흥적으로 만들어 덧대는 행위를 엄격히 금지합니다.
   * 모든 수정은 기존에 확립된 모듈의 정규 라이프사이클과 인터페이스 규격 내부에서만 단일 진실 공급원(SSOT)으로 해결해야 합니다.
2. **불필요한 `st.rerun()` 남발 및 세션 복제 방지 (Zero-Unnecessary-Rerun Law)**:
   * 액션(통합 병합, 파일 로드, 저장 등) 완료 알림 배너(`render_auto_dismiss_alert`)는 해당 액션바 바로 아래에서 자연스러운 CSS 3.6초 페이드아웃 애니메이션으로 표출되어야 합니다.
   * 알림 직후 불필요하게 `st.rerun()`을 강제 호출하여 화면 깜빡임, 세션 복제(Ghost DOM), 배너 증발을 유발하는 행위를 원천 차단합니다.

### 7.2. Streamlit 폼 컨트롤 텍스트 오버라이드 정석 표준 (-webkit-text-fill-color SSOT)
1. **BaseWeb 및 `<input>` 태그 직접 타겟팅**:
   * Streamlit 1.50+ / 1.67+ 의 `st.selectbox`, `st.text_input` 등 입력 컴포넌트는 내부적으로 `<input readonly>` 또는 `<input>` 태그로 선택 값을 렌더링합니다.
   * 드랍박스나 인풋의 텍스트 색상을 커스터마이징할 때 `div`나 `span`에만 스타일을 주면 전역 흰색(#FFFFFF) 스타일이 우선하므로, 반드시 해당 컴포넌트의 공식 키(`.st-key-... input`) 또는 고유 스코프 하위의 **`input` 태그를 직접 타겟팅**해야 합니다.
2. **`-webkit-text-fill-color` 필수 병기**:
   * 크롬, 엣지 등 WebKit 계열 브라우저는 `color`보다 `-webkit-text-fill-color`를 우선 렌더링하므로, 커스텀 폰트 색상(예: `#C084FC`) 부여 시 반드시 `-webkit-text-fill-color: #C084FC !important;`를 1:1로 함께 지정합니다.

### 7.3. 대시보드 시각화 다층 안전 조회 원칙 (Multi-Tier Robust Metric Retrieval)
1. **지표 조회 단일 필드 의존 금지**:
   * 대시보드 비교 차트(`PlotterProject`, `PlotterTire`)에서 성능 지표를 조회할 때, 단일 필드(`an.summary["지표"]`)에만 의존하여 빈 데이터프레임이나 컬럼 누락 시 `KeyError`로 차트 전체가 크래시되는 것을 금지합니다.
   * 반드시 **① 분석기 요약(`an.summary`) → ② 타이어 요약(`tire.result.summary`) → ③ 프로젝트 종합 요약(`project.summary`) → ④ 실측 레코드(`raw_records` 연산) → ⑤ 안전 기본값(0.0)**으로 이어지는 다층 방어(Multi-Tier Fallback) 헬퍼 메서드를 통해 안전하게 지표를 추출해야 합니다.

### 7.4. BaseMemory 직렬화 요약 데이터 영구 보존 원칙 (Summary/Detail Preservation Law)
1. **`target_attr_list`에 summary/detail 포함 절대 금지**:
   * `BaseMemory`를 상속받는 모든 물리 서브 분석기는 피클링 파일 저장(`save_project`) 시 수십 MB의 대용량 시계열 로우 데이터(`target_attr_list = ['df']`)만 직렬화에서 비워야 합니다.
   * 가벼운 결과 요약표인 `detail`과 `summary`를 `target_attr_list`에 포함하여 파일 로드 시 요약 데이터가 영구 유실되는 결함을 원천 금지합니다.

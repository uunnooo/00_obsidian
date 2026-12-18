---
id: "hydroplaning_project_dashboard"
title: "실차 수막현상(Hydroplaning) 시험 데이터 분석 플랫폼 개발 프로젝트"
type: project
category_main: 회사_업무
category_sub: 수막현상분석
date: 2026-11-12
status: 진행중
tags:
  - 회사_업무
  - 수막현상
  - Hydroplaning
  - HLA
  - HLO
  - unoUtil
  - PyQt5
  - 대시보드
  - MOC
aliases:
  - Hydroplaning_대시보드
  - 수막현상분석_대시보드
  - HydroplaningProgram
  - 00_Hydroplaning_대시보드
---

# 🌊 실차 수막현상(Hydroplaning) 시험 데이터 분석 플랫폼 개발 프로젝트 (Master MOC)

> ⚡ **Quick Jump**: [📅 1. 체인지로그](#-1-프로젝트-주요-버전-이력-changelog-타임테이블) · [🏛️ 2. 시스템 아키텍처](#️-2-수막현상-시험-및-시스템-아키텍처) · [🔄 3. unoUtil v2.0 마이그레이션](#-3-unoutil-차세대-표준v20-마이그레이션-매핑) · [📈 4. 핵심 데이터 파이프라인](#-4-핵심-분석-알고리즘-및-데이터-파이프라인) · [✅ 5. 향후 로드맵](#-5-향후-로드맵-및-액션-아이템-action-items)

> [!ABSTRACT] 🚀 수막현상(Hydroplaning) 전문 분석 플랫폼
> 본 프로젝트는 실차 수막현상 시험 데이터(VBOX 계측기 `*.vbo` 원시 데이터 및 `*.sdf` 가공 데이터)를 기반으로 **횡수막(HLA: Hydroplaning Lateral)**과 **종수막(HLO: Hydroplaning Longitudinal)** 거동을 정밀 분석하고, 사내 표준 프레임워크인 **`unoUtil v2.0+`** 12대 공식 도메인과 완벽히 연동되는 PyQt5 기반 통합 GUI 분석 도구입니다.

---

## 📅 1. 프로젝트 주요 버전 이력 (Changelog 타임테이블)

| 버전 | 날짜 | 작업자 | 핵심 수정 및 개발 내역 (Changelog) | 상태 |
| :--- | :---: | :---: | :--- | :---: |
| **v1.3 (Official)**<br/>*(Core v4.82)* | 2026-12-18 | uno &<br/>Gemini | 🌊🚀 **[수막시험 대시보드 공식 ver 1.3 릴리즈 (Core v4.82) - 테마 SSOT 일원화, 인라인 색상 하드코딩 완전 박멸, 엑셀 보고서 엔진 정합 및 플로터 축 헬퍼 단일화 완결]**<br/>• **테마 SSOT 일원화 및 인라인 색상 61건 전수 박멸**: `tab_tire.py` 내의 Plotly 트레이스/마커 및 HTML KPI 카드에 산재하던 61건의 인라인 hex 색상을 8대 도메인 컬러 SSOT 팔레트(`CLR_PRIMARY`, `CLR_EXCLUDED`, `CLR_VALID`, `CLR_FIT`, `CLR_FILTERED`, `CLR_HIGHLIGHT`, `CLR_MUTED`, `CLR_WHITE`)로 전면 일원화<br/>• **위젯 물음표(`?`) 유발 `help=` 속성 37건 전수 제거 (Rule 5 준수)**: Tire 탭 및 Project 탭 위젯 라벨 옆에 지저분한 원형 물음표 아이콘을 발생시키던 `help=` 파라미터를 전수 제거하여 클린 테크 룩 완성<br/>• **엔진(`engine.py`) 심볼 누락 복원 및 선언 순서 정상화**: `__all__`에 선언된 20여 개 공통 심볼의 명시적 import/re-export를 완결하고, `DASHBOARD_DIR` 선언 순서를 상단으로 재배치하여 잠재적 `AttributeError` 원천 차단<br/>• **멀티시트 엑셀 보고서 엔진(`engine_excel.py`) 정합**: 함수 내부 불필요 중복 재-임포트(`import io, openpyxl, Font...`) 완전 제거 및 보고서 표준 폰트(`"맑은 고딕"`) 통일<br/>• **플로터 축/그리드 제어 헬퍼 단일화 (`apply_common_axes`)**: `plotter_tire.py`와 `plotter_project.py`에 중복 복제되어 있던 20줄 분량의 축 범위/그리드 제어 코드를 코어 연산 모듈인 `func_hydroplaning.apply_common_axes`로 승격 단일화<br/>• **기상 탭(`tab_weather.py`) 인-펑션 try-import 제거 및 상단 표준 import 일원화** | 🌟 공식배포 |
| **v4.45** | 2026-11-26 | uno &<br/>Gemini | 🌊 **차세대 웹 스튜디오 `Hydroplaning Studio` (`unoUtil.vehicle_test.hydroplaning.dashboard`) 완결: PyQt5 레거시 완전 극복, acc_brk 전사 공통 프레임워크 1:1 완벽 정합, 실차 계측 원본(GOLF7) 벤치마크 데모 및 다크 홀로그램 인터랙티브 QC 체계 구축** ([[2026-11-26_v4.45_수막시험_대시보드_acc_brk_공통프레임워크_완벽정합_및_다크홀로그램QC_성능보정_완결_종합보고서|v4.45 종합보고서]] · [[00_unoUtil_모듈개발_대시보드|unoUtil 마스터 MOC]])<br/>• **Streamlit 기반 차세대 웹 대시보드 공식 전환**: 과거 PyQt5 데스크톱 GUI의 한계를 극복하고 가감속/제동(`acc_brk`)과 100% 동일한 5대 멀티 탭 웹 UI 프레임워크로 전면 전환<br/>• **실차 계측 원본 벤치마크 데모 구축**: 한국테크노링 폭스바겐 GOLF 7세대 실차 5대 타이어 원본 데이터셋(`demo_hydro_real_hla.pjt.gz`, `demo_hydro_real_hlo.pjt.gz`) 인메모리 캐싱 지원<br/>• **Tire 탭 고해상도 인터랙티브 QC 및 분리 렌더러 탑재**: HLA 3열(피팅+원호궤적+Lap선별) 및 HLO 4열 프로파일 QC 완비, 선회 원호 궤적과 속도별 횡가속도 2대 개별 물리 차트 분리 및 다크 홀로그램 테마 연동<br/>• **Project 탭 `Correct` 엔진 위임 성능보정 및 순서 드래그앤드롭 정렬 연동** | ✅ 완료 |
| **v2.1** | 2026-11-16 | uno &<br/>Gemini | 🌊 **수막 시험(Hydroplaning - HLA/HLO) 최상위 배치 파이프라인(t_hydroplaning) 안정화, 공식 시험법 4차 다항 회귀 피팅 모델 복원 및 개별 타이어·프로젝트 비교 시각화 엔진 완전 연동**<br/>• **공식 시험법 4차 다항 회귀 피팅 모델 및 고속 외삽 로직 100% 복원**: calc_curve_fit_lateral 내 잘못 들어간 조기 return 문을 제거하여, 이전 모듈의 공식 로직인 마지막 4점 기반 고속 음수 외삽(-0.01g 이하) 제로 크로싱 합성 후 4차 다항 회귀(Polynomial 4th, 옵션 3차/5차/Spline) 완벽 복원<br/>• **개별 타이어 시각화(	ire.plot()) 및 프로젝트 비교 시각화(project.plot()) 전수 연동**: 타이어 등록 루프에서 각 타이어의 실측 산포·이론곡선·피팅곡선·MaxG/V1/V2가 표시된 개별 상세 차트 4종 및 프로젝트 비교 차트 1종(총 5종) 일괄 생성/저장 체계 구축<br/>• **plot=True 시 비차단 화면 표시(창 유지) 지원**: close_tire, close_pjt 기본값을 동적 판정(plot=True 시 기본 close=False)으로 개선하여 화면 창 닫힘 문제 해결<br/>• **주행시험장(트랙) 상시 자동 식별 및 컷포인트 분배 체계 안정화**: GPS 좌표로부터 시험장을 상시 자동 식별하여 올바른 트랙 컷포인트 적용 | ✅ 완료 |
| **v2.0** | 2026-11-12 | uno &<br/>Gemini | 🔄 **사내 최신 표준 프레임워크 `unoUtil v2.0` (12대 공식 도메인) 전면 마이그레이션 상세 기술 전면 전환 및 VBO 비정상 시간 헤더 방어 패치 완결**<br/>• **레거시 의존성 전수 진단 및 신규 API 1:1 매핑 확립**: 구형 함수형 다중파일 로더(`unoUtil.readDataFile.ReadDataFile`)를 차세대 객체지향 `unoUtil.file_reader.FileDataReader`로 전환하고, 구형 신호처리 함수(`unoUtil.unoPostProcessing.SP_*`) 3종을 최신 `unoUtil.signal_process.post_process`(`moving_average`, `merge_data`, `find_continuous_interval`) 공식 표준 API로 1:1 전면 치환하는 마이그레이션 사양 완비<br/>• **`VBOParser` 비정상 시간 헤더(`@ 45:52`) 파싱 크래시 원인 규명**: `hylat/C1.VBO` 계측 파일 헤더의 유효하지 않은 시간 포맷으로 인해 유발되던 `ValueError: hour must be in 0..23` 예외를 규명하고, `datetime.time` 변환 시 안전한 폴백(`try ... except ValueError`)을 적용하는 프레임워크 보강안 도출<br/>• **`Hydroplaning_func.py` 및 `HydroplaningProgram_GUI.py` 4단계 전환 파이프라인 수립**: HLA(Tab 1) 및 HLO(Tab 3)의 계측 파일 배치 로딩 구조 개편 및 9개소 `SP_Merge` 전수 치환 검증 계획 확립 | ✅ 완료 |
| **v1.0** | 2024-12-18 | uno | 🚀 **HydroplaningProgram PyQt5 기반 초기 GUI 분석 도구 구축**<br/>• 횡수막(HLA) 및 종수막(HLO) 시험 데이터 시각화 및 유효 구간 슬라이싱 기능 구현<br/>• SDF 파일 포맷 생성 및 결과 비교(Compare) 탭 탑재 | ✅ 완료 |

---

## 🏛️ 2. 수막현상 시험 및 시스템 아키텍처

```mermaid
flowchart TD
    A["실차 계측 원시 데이터 (*.vbo)"] --> B["FileDataReader (unoUtil.file_reader)"]
    B --> C["데이터 전처리 & 결측치 정제"]
    C --> D{"시험 모드 분류"}
    
    subgraph HLA ["횡수막 분석 (Hydroplaning Lateral)"]
        D -->|HLA| E1["GPS 윈도우 슬라이싱 (cut_data)"]
        E1 --> E2["연속 구간 검출 (find_continuous_interval)"]
        E2 --> E3["유효 거리 구간 산출 (effdistlist)"]
        E3 --> E4["횡가속도 최소 피크 및 평균 분석 (find_testidx_hla)"]
        E4 --> E5["다항회귀 및 3차 스플라인 피팅 (Cubic Spline)"]
    end

    subgraph HLO ["종수막 분석 (Hydroplaning Longitudinal)"]
        D -->|HLO| F1["휠속도(WSS) 채널 매핑 다이얼로그 (HLODialog_3)"]
        F1 --> F2["차속 대비 휠슬립률(Slip Ratio) 계산"]
        F2 --> F3["구간별 데이터 병합 및 평활화 (merge_data)"]
        F3 --> F4["기준 슬립(Refer Slip) 도달 속도 및 진입거리 산출"]
    end

    E5 --> G["SDF 결과 파일 생성 & 상호 비교 (Compare 탭)"]
    F4 --> G
```

### 1. 횡수막 시험 (HLA: Hydroplaning Lateral Acceleration)
* **목적**: 젖은 원선회 노면(수심 5~10mm) 진입 시 원심력과 수막현상으로 인한 횡가속도($G_y$) 저하 및 그립 한계 차속 평가.
* **주요 측정 지표**: 진입 속도($V$), 최대 횡가속도($G_{\text{max}}$), 수막 발생 속도($V_1, V_2$), 포락 면적(Area).

### 2. 종수막 시험 (HLO: Hydroplaning Longitudinal)
* **목적**: 직선 수막 트랙에서 직진 가속 중 구동륜의 수막 부상으로 인한 슬립률 급증($\text{Slip} \ge 10\% \sim 15\%$) 시작 속도 측정.
* **주요 측정 지표**: 기준 슬립률 도달 속도($V_{\text{slip}}$), 4륜 휠스피드 거동, 유효 주행 거리.

---

## 🔄 3. unoUtil 차세대 표준(v2.0) 마이그레이션 매핑

| 구분 | 레거시 구문 (Old unoUtil) | 최신 표준 구문 (unoUtil v2.0) | 세부 변경 내역 |
| :--- | :--- | :--- | :--- |
| **파일 로더** | `from unoUtil.readDataFile import ReadDataFile` | `from unoUtil.file_reader import FileDataReader` | 함수형 튜플 리스트 반환 방식에서 객체지향 `FileDataReader` 인스턴스 배열 방식으로 전환 (`reader.file_name`, `reader.data` 직접 참조) |
| **이동평균** | `from unoUtil.unoPostProcessing import SP_MovingAverage` | `from unoUtil.signal_process.post_process import moving_average` | `moving_average(data, window=..., plot=False)`로 표준화 (Zero-phase filtfilt 기반) |
| **연속구간** | `from unoUtil.unoPostProcessing import SP_FindContinue` | `from unoUtil.signal_process.post_process import find_continuous_interval` | `find_continuous_interval(cutdata, clv=1, clen=100)`으로 함수명 표준화 (시리즈 리스트 반환 동일) |
| **데이터병합** | `from unoUtil.unoPostProcessing import SP_Merge` | `from unoUtil.signal_process.post_process import merge_data` | `merge_data(select_df, window=20, plot=False)`로 함수명 표준화 (2차원 데이터 양방향 이동평균) |

---

## 📈 4. 핵심 분석 알고리즘 및 데이터 파이프라인

### 1. FileDataReader 배치 로딩 패턴
기존 `ReadDataFile`의 `[[file_name, df], ...]` 튜플 의존성을 `FileDataReader` 인스턴스 순회 구조로 현대화합니다:
```python
readers = [
    FileDataReader(
        p,
        chname=True,
        date=True,
        unit=False,
        delch=True,
        headendline=300,
        reftime={'Time': 9},
        verbose=False
    )
    for p in self.fpath
]
for reader in readers:
    file_name = reader.file_name
    df = reader.data.copy()
    # 전처리 및 슬라이싱 파이프라인 수행
```

### 2. VBOParser 비정상 시간 헤더 방어 조치
* **취약점**: VBOX 계측 파일 헤더에 비정상적인 시간(`@ 45:52`)이 적혀있을 때 `datetime.time`에서 `ValueError: hour must be in 0..23`가 발생하여 로드가 실패하던 문제.
* **해결책**: `unoUtil/file_reader/parsers/vbo_parser.py` 내부 `_extract_save_date` 메서드에서 시간 변환을 `try ... except ValueError`로 감싸 파싱 실패 시 `datetime.time(0, 0)`으로 안전하게 폴백되도록 방어 로직 강화.

---

## ✅ 5. 향후 로드맵 및 액션 아이템 (Action Items)

- [x] **[마이그레이션]** `Hydroplaning_func.py` 내 `SP_MovingAverage` ➔ `moving_average` 치환
- [x] **[마이그레이션]** `HydroplaningProgram_GUI.py` 내 상단 import 및 `ReadDataFile` ➔ `FileDataReader` 배치 로더 전면 전환
- [x] **[마이그레이션]** GUI 내부 9개소 `SP_Merge` ➔ `merge_data` 표준 치환
- [x] **[안정성 보강]** `unoUtil.file_reader.parsers.vbo_parser` 비정상 시간 헤더 방어 패치 적용
- [x] **[통합 검증]** `Long/*.VBO` 및 `hylat/*.VBO` 실측 데이터를 활용한 GUI 전 기능(HLA, HLO, Compare) 통합 테스트

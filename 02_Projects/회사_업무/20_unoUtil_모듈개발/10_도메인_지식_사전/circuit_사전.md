---
id: "unoutil_dict_circuit"
title: "circuit 모듈 사전"
type: resource
category_main: 회사_업무
category_sub: unoUtil_사전
date: 2026-11-12
status: 상시운용
tags:
  - 회사_업무
  - unoUtil
  - unoUtil_사전
  - 파이썬_프레임워크
  - vehicle_test
  - circuit
  - handling
  - 조종안정성
  - 서킷주행
aliases:
  - "circuit_사전"
  - "circuit 모듈 사전"
  - "unoUtil_circuit_사전"
  - "서킷_핸들링_사전"
---

# 📖 circuit 모듈 사전 (Domain Engineering Guide)

> ⚡ **Quick Jump**: [🎯 1. 설계 철학](#-1-설계-철학-및-모듈-개요) · [📚 2. 배경 지식](#-2-배경-지식-및-이론-지식-허브) · [🏗️ 3. 아키텍처](#️-3-아키텍처-및-데이터-파이프라인) · [🚀 4. 실전 워크플로우](#-4-실전-워크플로우-및-종합-스니펫) · [🛠️ 5. 트러블슈팅](#️-5-트러블슈팅-및-튜닝-노하우) · [📊 6. 실차 검증 결과](#-6-3대-공식-시험장-실차-검증-결과)

> [!ABSTRACT] 💡 모듈 사전 작성 원칙
> 1. **코드 매뉴얼 분리**: 세부 함수/클래스 단위의 1:1 API 매뉴얼(`*.md`)은 소스 코드 폴더(`unoUtil/vehicle_test/circuit/`) 내부에 격리 보관합니다.
> 2. **본 문서의 역할**: 본 사전 문서는 오프라인 환경에서도 전체 서킷/핸들링 시험 데이터 분석 시스템 구조와 실전 사용법, 엔지니어링 물리 배경을 완벽히 조망하는 **'서킷 조종안정성 도메인 종합 바이블'** 입니다.
> 3. **지식의 원자화 (SSOT)**: 독립적인 물리 수식(Haversine, 조향 응답 지연, 언더스티어 구배, Signed CTE 등)은 영구 지식 노트(`04_Resources`) 및 도메인 지식 사전으로 연결 관리합니다.

---

## 🎯 1. 설계 철학 및 모듈 개요

### 1.1. 모듈의 탄생 배경과 목적
* **기존 방식의 한계**:
  - 과거 실차 조종안정성(Handling) 및 서킷 주행 시험은 드라이버의 주관적 감성 평가(Rating)에 크게 의존하거나, 랩 타임 및 코너 구간을 수동으로 마킹하여 분석가마다 섹션 분할 오차가 심각하게 발생했습니다.
  - 조향 응답 시간 지연(Steering Delay), 선회 한계 언더스티어 구배($K_{us}$), 주행 궤적 편차(Cross-Track Error) 등 타이어 성능을 객관적으로 입증할 수 있는 핵심 동역학 물리 지표를 추출하는 표준화된 자동 파이프라인이 부재했습니다.
* **해결 과제**:
  - GPS 위경도 좌표만으로 전 세계 주요 시험장(한국테크노링, 스페인 IDIADA, 독일 Pferdsfeld, ATP 등)을 자동 식별.
  - 사전 정의된 컷포인트(Lap point 및 Corner Sections) 게이트를 기준으로 전체 주행 시계열을 단 0.1초 만에 랩(LapNum)과 섹션(Section)으로 자동 분할.
  - 조향 입력(VehSWA)과 차량 응답(AngrZ, ReferAccLateral) 간의 영점 교차 및 1차 미분 피크 시간차를 정밀 계산하여 조향 응답성 정량화.
  - 기준 주행 라인(Reference Trajectory) 대비 실제 주행 라인의 Signed Cross-Track Error(좌측 +, 우측 -)를 산출하여 드라이버의 주행 라인 유지력 및 언더/오버스티어 이탈 거동 규명.
* **핵심 제공 가치**:
  - 드라이버의 주행 편차를 통계적으로 정규화하고, 타이어 간의 한계 그립(Peak Grip), 조향 응답성(Response Delay), 궤적 추종성(Tracking Error) 차이를 **100% 객관적인 수치 지표와 재현 가능한 물리 모델**로 증명.

### 1.2. 아키텍처 설계 사상
* **Zero Physical Legacy & Clean Architecture**:
  - 과거 과도기적 스크립트(`hndl_test.py`, `analysis_test_data.py`)를 완전히 폐기하고, 최상단 8대 공통 코어(`BaseMemory`, `BaseTire`, `BaseProject`, `Correct`, `VehicleDynamic`, `sensor_sync`, `param_resolver`, `ExcelReportBuilder`)를 상속하는 객체지향 4계층(`vt_circuit` 래퍼 ➔ `VTCircuitProject` ➔ `VTCircuitTire` ➔ `analyzers/` 6대 물리 서브분석기)으로 직교화.
* **다형성 및 단위 안전성 (Robust GPS Handling)**:
  - VBOX 특유의 분 단위(Minutes, `ddmm.mmmm`) 포맷과 일반 소수점 도 단위(Degrees, `deg`)를 런타임에 자동 판별하여 유연하게 단위 정규화.
  - 서킷 게이트 진입 시 순간적인 GPS 노이즈 및 엣지 떨림을 방어하기 위한 30초 디바운싱(Debouncing) 안전 가드 내장.

---

## 📚 2. 배경 지식 및 이론 (지식 허브)

> [!NOTE] 🧠 서킷 조종안정성 핵심 공학 이론
> *영구 지식 저장소 및 도메인 지식 사전과 연계된 핵심 물리 개념입니다.*

1. **Haversine 대원 거리 (Great-Circle Distance)**:
   - 구면 지구 반지름($R \approx 6,371\text{ km}$) 상에서 두 위경도 좌표 $(\phi_1, \lambda_1)$과 $(\phi_2, \lambda_2)$ 간의 최단 거리를 산출:
   $$a = \sin^2\left(\frac{\Delta \phi}{2}\right) + \cos \phi_1 \cos \phi_2 \sin^2\left(\frac{\Delta \lambda}{2}\right)$$
   $$d = 2R \cdot \arctan2\left(\sqrt{a}, \sqrt{1-a}\right)$$
2. **조향 응답 지연 (Steering Delay)**:
   - **Zero-crossing Delay**: 스티어링 휠이 중립($\text{VehSWA} = 0$)을 통과하는 순간 대비 요레이트($r = \text{AngrZ}$) 및 횡가속도($a_y$)가 0을 통과하는 시간차 ($\Delta t_0$).
   - **Derivative Delay**: 조향 속도($\dot{\delta} = \frac{d\text{VehSWA}}{dt}$)의 국소 피크 시점 대비 $\dot{a}_y, \dot{r}$ 피크 시점 간의 시간차 ($\Delta t_{\text{peak}}$).
   - **KDE 대표값 (Dominant Peak)**: Gaussian Kernel Density Estimation을 통해 주행 중 발생하는 수십 회의 조향 이벤트 중 가장 밀도가 높은 최빈 응답 지연 시간(Peak Delay)을 강건하게 추정.
3. **언더스티어 구배 (Understeer Gradient, $K_{us}$)**:
   - 정상 선회(Steady-state Cornering) 상태에서 횡가속도 $a_y$ (단위: $g$) 대비 실차 조향각 $\delta$ (단위: $\text{deg}$)의 1차 회귀 기울기:
   $$K_{us} = \frac{\partial \delta}{\partial a_y} \quad [\text{deg/g}]$$
4. **Signed Cross-Track Error (Signed CTE, $e_{ct}$)**:
   - 기준 랩(Ref Lap)의 2D 평면 좌표계에 대해 $k\text{-d Tree}$를 구축하고, 대상 주행 궤적점 $P(x, y)$의 최근접 기준점 $Q(x_0, y_0)$ 및 진행 방향 벡터 $\vec{T}$와의 외적($\vec{T} \times \vec{PQ}$)을 통해 부호를 판별:
   $$e_{ct} = \operatorname{sign}\left(T_x \cdot \Delta y - T_y \cdot \Delta x\right) \cdot \|\vec{PQ}\|$$
   (좌측 편차: $+$, 우측 편차: $-$)
5. **전체 조향 지연(Total Steering Delay) 및 횡가속도/요레이트 기여율 모델**:
   - 실차 조향 응답 시 횡가속도 지연($T_{a_y}$)과 요레이트 지연($T_{\text{yaw}}$)을 결합한 통합 조향 지연 시간($T_{\text{total}}$) 및 상대적 기여율($P_{a_y}, P_{\text{yaw}}$) 산출:
   $$T_{\text{total}} = T_{a_y} + T_{\text{yaw}}$$
   $$P_{a_y} = \frac{T_{a_y}}{T_{\text{total}}} \times 100\%, \quad P_{\text{yaw}} = \frac{T_{\text{yaw}}}{T_{\text{total}}} \times 100\%$$
   - 영점 교차 지연(Zero-Crossing)과 1차 미분 피크 지연(Derivative Peak) 각각에 대해 전체 지연 샘플 분포 및 가우시안 KDE 피크값을 도출하여, 타이어의 초기 반응성(Turn-In Response)과 요/횡거동 위상 조화성을 입체적으로 정량화.
6. **주파수 도메인 조향 전달함수 고해상도 CSD 및 Savitzky-Golay 모델 (`calc_steering_delay_bode`)**:
   - 순수 코너 선회 구간($T=2.5\text{ s}$)에 대해 75% 오버랩 슬라이딩 윈도우 및 고밀도 제로 패딩($N_{\text{FFT}}=4096$)을 적용하여 Welch 상호 파워 스펙트럼 밀도(CSD) 기반 전달함수 $H(f)$ 산출:
   $$H_{\text{yaw}}(f) = \frac{P_{\text{swa, yaw}}(f)}{P_{\text{swa, swa}}(f)}, \quad H_{a_y}(f) = \frac{P_{\text{swa, } a_y}(f)}{P_{\text{swa, swa}}(f)}$$
   - 3차 Savitzky-Golay 다항 필터로 국소 피크 깎임과 위상 왜곡 없이 고주파 산란 노이즈만 제거하며, 스펙트럼 코히어런스($\gamma^2 \ge 0.50$) 및 시간역합성 분산 설명력($\text{VAF} \ge 65\%$, $r \ge 0.80$)을 통해 실차 계측 데이터와의 적합도를 수학적으로 검증.

---

## 🏗️ 3. 아키텍처 및 데이터 파이프라인

### 3.1. 엔드-투-엔드 데이터 흐름도

```mermaid
flowchart TD
    VBO["계측 원천 파일 (*.VBO / *.CSV)"] --> Reader["FileDataReader\n(표준 채널 매핑 & Asia/Seoul 타임존 자동 산출)"]
    Reader --> Sync["sensor_sync\n- GPS 차속 vs CAN 휠속 2-Tier 스마트 동기화\n- 휠속도 및 조향각 시간축 선제 정렬"]
    Sync --> Dynamic["VehicleDynamic.make_standard_df\n- 동역학 좌표계 정렬\n- 조향 기어비(gear_ratio) 기반 순수 타이어 슬립각(ReferSlipFrontTire) 산출"]
    Dynamic --> Cutpoint["CircuitCutpoint\n- GPS 좌표 기반 서킷 자동 식별 (Technoring/IDIADA/Pferdsfeld/ATP)\n- 랩 분할선(Lap point) 및 코너별 게이트(Sections) 로드"]
    Cutpoint --> Split["calc_lap_section_split\n(LapNum & Section 컬럼 1:1 부여)"]
    Split --> Analyzers["8대 물리 서브 분석기 (circuit/analyzers/)"]

    subgraph Sub_Analyzers [BaseMemory 기반 8대 물리 서브 분석기]
        Analyzers --> A1["AnLapTime\n(랩타임, 섹션시간, IQR 이상치, 일관성지수)"]
        Analyzers --> A2["AnSteeringDelay\n(영점교차 + 미분피크 + MAD 3.0 조향지연)"]
        Analyzers --> A3["AnUndersteerGradient\n(선회 K_us 구배 & Pacejka MF/RF 피팅)"]
        Analyzers --> A4["AnYawGainStability\n(요레이트 게인 & 코너탈출 요진동 감쇄안정성)"]
        Analyzers --> A5["AnGripLimit\n(피크/평균/p95 한계 횡가속도)"]
        Analyzers --> A6["AnRacingLine\n(기준 랩 대비 k-d Tree Signed CTE 궤적오차)"]
    end

    A1 --> Tire["VTCircuitTire\n(단일 타이어 54개 지표 및 프로젝트 60대 지표 요약 & 온디맨드 자가 복원)"]
    A2 --> Tire
    A3 --> Tire
    A4 --> Tire
    A5 --> Tire
    A6 --> Tire
    Tire --> Pjt["VTCircuitProject\n- 컨트롤 타이어(C1) 기준 시계열 선형 트렌드 보정 (Correct)\n- 정/역지표 자동 분류 (100 기준 지수화)"]
    Pjt --> Out1["Gzip 압축 직렬화 파일 (*.pjt)"]
    Pjt --> Out2["기업 표준 서식 다중 시트 엑셀 리포트 (*.xlsx)"]
    Pjt --> Out3["PlotterProject (비교 막대 차트 & 5축 레이더 차트)"]
```

### 3.2. 핵심 서브모듈 및 역할 분담표

| 서브모듈 파일명 | 담당 클래스 / 함수 | 핵심 책임 및 역할 |
| :--- | :--- | :--- |
| **`vt_circuit.py`** | `vt_circuit` | 서킷 실차 시험 원스톱 배치 멀티프로세싱 최상위 5줄 래퍼 함수 |
| **`vt_circuit_project.py`** | `VTCircuitProject` | 멀티 타이어 관리, 컨트롤 타이어 시계열 선형 보간 및 엑셀 리포트 빌더 (`BaseProject` 상속) |
| **`vt_circuit_tire.py`** | `VTCircuitTire` | 단일 타이어 전처리, 랩/섹션 분할 및 8대 서브 분석 오케스트레이터 (`BaseTire` 상속) |
| **`circuit_cutpoint.py`** | `CircuitCutpoint` | GPS 좌표 기반 서킷 자동 식별 및 랩/코너 게이트 레지스트리 |
| **`plotter_tire.py`** | `PlotterTire` | 단일 타이어 7대 통합 대시보드(조향지연 전체 딜레이 & $A_y$+Yaw 누적 바 차트 포함) 및 온디맨드 트랙맵 (Non-blocking) |
| **`plotter_project.py`** | `PlotterProject` | 타이어별 랩타임/파라미터 비교 막대 차트(지연 누적 바), 5축 레이더 차트, 2x2 조향 지연 종합 비교 대시보드 (Non-blocking) |
| **`func_circuit.py`** | 순수 물리 연산 함수군 | Haversine, 랩분할, 조향지연, K_us, MF/RF 커브피팅, Signed CTE 등 13대 물리 연산 |
| **`an_course_in_out.py`** | `AnCourseInOut` | 코너 진입(Turn-In) vs 탈출(Turn-Out) 조향 각속도, 피크 그립 및 언더스티어 비대칭 분석 |
| **`an_side_slip.py`** | `AnSideSlip` | 차체 COG 및 전/후륜 횡슬립각, 코너링 강성 및 직진 오프셋 영점 보정 |
| **`an_lap_time.py`** | `AnLapTime` | 랩 및 섹션 주행시간 집계, 최적 랩 선정 및 일관성 지수 산출 |
| **`an_steering_delay.py`** | `AnSteeringDelay` | 영점교차 + 미분피크 결합 및 MAD 3.0 조향 응답 지연시간 산출 |
| **`an_understeer_gradient.py`**| `AnUndersteerGradient` | 선회 횡가속도 대 조향각 선형 구배 및 Magic Formula 비선형 피팅 |
| **`an_yaw_gain_stability.py`** | `AnYawGainStability` | 정상 선회 요레이트 게인, 시그모이드 핸들링 밸런스(US/OS), 이론 요오차($r_{\text{ref}}-r=-\dot{\beta}$), 4사분면 요안정성 대역폭 면적 및 2x3 통합 대시보드 |
| **`an_grip_limit.py`** | `AnGripLimit` | 피크 횡가속도, p95 횡가속도 및 코너별 한계 그립 통계 |
| **`an_racing_line.py`** | `AnRacingLine` | 기준선 대비 k-d Tree 직교 편차(Signed CTE) 및 주행 라인 분석 |

---

## 🚀 4. 실전 워크플로우 및 종합 스니펫

> [!TIP] 💡 초간결 5줄 원스톱 실무 실행 템플릿
> 디렉터리 경로만 전달하면 파일 스캔부터 멀티프로세싱 분석, 컨트롤 타이어 보정, 엑셀 및 피클 저장이 100% 자동 완료됩니다.

```python
"""
서킷 조종안정성(Handling) 원스톱 실무 파이프라인
"""
from pathlib import Path
from unoUtil.vehicle_test.circuit import vt_circuit

# 1. 원스톱 파이프라인 가동 (전체 CPU 코어 병렬 가속)
pjt = vt_circuit(
    path=Path(r"D:\uno\Python\Projects\unoUtil\test_data\handling\Technoring"),
    circuit="technoring",  # 자동 감지 또는 프리셋 지정 (technoring, idiada, pferdsfeld, atp)
    wheel_base=2.68,
    gear_ratio=13.61,
    ref_kwd="c",           # 컨트롤 타이어(C1) 기준 시계열 선형 보간
    n_jobs=-1,             # 전체 CPU 멀티프로세싱 가속
    excel=True,            # 기업 표준 서식 엑셀 보고서 자동 출력
    save_pjt=True,         # Gzip 압축 초경량 프로젝트 파일(.pjt) 저장
)

# 2. 보정 요약 결과 확인
print(pjt.summary[["TestTireSet", "Datetime", "lap_time_mean", "index_lap_time_mean", "ReferAccLateral_delay", "index_ReferAccLateral_delay"]])
```

---

### 5.4. 서킷 모듈 시간축 정규화 및 대표 이벤트 추출 (v4.23)
* **증상**: 
  1. VBOX(.vbo) 파일의 HHMMSS.sss 타임스탬프가 분(minute) 단위 변경 시 발생하는 40.01초 가상 시간 점프.
  2. 서킷 주행 중 조향 응답성 분석을 위한 가장 역동적인 대표 구간 탐색의 어려움.
  3. 미세한 조향 채터링으로 인한 코너 진입/탈출 태깅 노이즈.
* **조치**:
  1. **시간축 정규화**: `normalize_circuit_time` 함수를 신설하여 분 점프 및 60초 롤오버를 감지하고 연속 경과 초(Seconds)로 시계열을 정규화하여 랩타임 계산 및 신호 오버랩 왜곡 방지.
  2. **대표 이벤트 추출**: `find_representative_steering_event` 및 `find_representative_corner_event`를 도입하여, 조향 반전 에너지가 최대인 구간 및 Turn-In/Apex/Turn-Out이 완벽히 이어지는 5초 구간을 자동 탐색.
  3. **채터링 방어 및 정밀화**: `calc_course_in_out`에 300ms 스무딩 미분 + `min_segment_len`(15샘플=0.15초) 기반 라벨링 + 미세 갭 브리징 로직을 적용하여 채터링 없는 연속된 진입/탈출 블록 판별.

---

## 🛠️ 5. 트러블슈팅 및 튜닝 노하우

### 5.1. 실차 데이터 특이점 및 예외 대응
* **VBO 파서 1열 시프트 버그 원천 해결 (`index_col=False`)**:
  - 현상: `pd.read_csv(sep=r'\s+', names=...)` 실행 시 `index_col=False` 미지정으로 인해 첫 번째 데이터 토큰(위성수 `sats`, 예: `030`)이 데이터프레임의 행 인덱스로 흡수되어, 전체 90개 컬럼이 1열씩 밀려 `time` 컬럼에 위도(`lat`, `2198.30`)가 들어오고 `ValueError: second must be in 0..59` 오류 발생.
  - 대응: `vbo_parser.py` C-engine 및 Python-engine의 `pd.read_csv` 호출부에 `index_col=False`를 명시하여 모든 컬럼이 1:1 정위치에 파싱되도록 완벽 해결.
* **온디맨드 자가 복원 락 재진입 데드락 방지 (`RLock` & Guard)**:
  - 현상: `_result.summary` 생성 과정에서 property getter를 호출할 때 `_restore_if_needed()`가 재귀 호출되어 `threading.Lock()` 환경에서 데드락 또는 타임아웃 발생.
  - 대응: `BaseTire`의 스레드 락을 `threading.RLock()`으로 전환하고, `_is_restoring` 가드 플래그를 장착하여 재귀 호출을 원천 차단.
* **다차원 컬럼 튜플(MultiIndex 호환 잔여물) 자동 플래트닝**:
  - 현상: `VehicleDynamic.make_standard_df` 수행 후 `('ReferAccLateral', 'm/ss')` 형태의 튜플 컬럼이 잔존하여 하위 분석기에서 문자열 인덱싱(`df['ReferAccLateral']`) 시 KeyError 발생.
  - 대응: 전처리 직후 `self.df.columns = [col[0] if isinstance(col, tuple) else str(col) for col in self.df.columns]` 표준 플래트닝을 자동 수행하도록 내장.

---

## 📊 6. 3대 공식 시험장 실차 검증 결과

실제 계측 데이터셋(18개 VBO 파일)을 대상으로 `vt_circuit` 멀티프로세싱 검증을 100% 통과하였습니다:

| 시험장 (서킷) | 계측 파일셋 | 분석 타이어 | 유효 랩 수 (타이어당) | 평균 랩타임 | 조향 횡지연 시간 | 보정 지표수 | 검증 상태 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **한국테크노링 (Technoring)** | `TR-T1` ~ `TR-T6` (6 VBO) | C1, T2~T6 | 10 ~ 11 Laps | ~67.7s | 242 ~ 258 ms | 62개 | ✅ 통과 |
| **스페인 이디아다 (IDIADA)** | `ID-T1` ~ `ID-T6` (6 VBO) | C1, T2~T6 | 4 ~ 8 Laps | ~111 ~ 125s | 228 ~ 255 ms | 62개 | ✅ 통과 |
| **독일 페어츠펠트 (Pferdsfeld)** | `PF-T1` ~ `PF-T6` (6 VBO) | C1, T2~T6 | 9 ~ 15 Laps | ~68 ~ 85s | 222 ~ 263 ms | 70개 | ✅ 통과 |

---

## 📊 7. WetHD 100% 호환 60대 핵심 결과 인자 및 7대 통합 대시보드

### 7.1. 60대 결과 인자(Output Metrics) 전수 매핑 매트릭스

| 카테고리 (분야) | 인자 수 | 주요 결과 인자 목록 | 비고 (물리적 의미) |
| :--- | :---: | :--- | :--- |
| **시험 조건 & 메타** | 7 | `PG`, `TestSet`, `Pattern`, `Compd`, `BeltAngle`, `RBelt`, `Day` | 시험장, 평가 패턴 및 타이어 스펙 메타데이터 |
| **주행 시간 & 직진율**| 3 | `LapTime`, `StraightRatio`, `TimeData` | 평균 랩타임, 서킷 내 직진 주행 비율, 시간 보간 궤적 객체 |
| **요레이트 게인 & 오차**| 18 | `Yawrate_gain_low/high/high_range`, `Yawrate_error_low/high/high_range`, `Yawrate_gain_normal_low/high/range`, `Yawrate_stability`, `Yawrate_range`, `Yawrate_max`, `Yawrate_*_fit`, `Yawrate_*_bin` | 저/고횡가속도 영역 조향각 대비 요레이트 게인, 모델 오차, 정규화 게인 및 요안정성 2D KDE 면적 |
| **한계 그립 & 마찰원** | 7 | `LateralGrip_max/min/abs_max`, `LongGrip_acc_max`, `LongGrip_brk_min`, `GG_area`, `GG_Plot` | 횡가속도 최대치(g), 제동/가속 한계 종가속도(g), 95% 분위수 복합 마찰원 면적 및 경계선 좌표 |
| **조향 응답 지연** | 3 | `ReferAccLateral_delay`, `AngrZ_delay`, `Datetime` | 조향 입력 대비 횡가속도/요레이트 물리적 시간 지연(s) 및 시험 일시 |
| **슬립각 & 조향각 구배**| 9 | `ReferSlipCOG`, `ReferSlipFront/Rear`, `ReferSlipFront/Rear_grad_raw`, `Slope_VehSWA`, `Slope_VehSWA_peak`, `VehSWA`, `VehSWA_grad_raw`, `VelHorizontal` | 직진 영점 보정 슬립각, 조향 각속도 및 언더스티어 구배 KDE 최빈 피크값 |
| **4분면 거동 비율** | 6 | `Q1_ratio`, `Q2_ratio`, `Q3_ratio`, `Q4_ratio`, `normal_level`, `count_level` | Ay 대 SWA 4분면 거동 분포 비율 및 카운터스티어 발생 레벨 |
| **차량 밸런스 지수** | 3 | `Balance`, `Balance_high`, `Balance_low` | 요레이트 게인 기반 시그모이드 차량 선회 밸런스 점수 (프로젝트) |
| **코스 이탈 횡편차** | 3 | `CourseOut_Inside_Mean`, `CourseOut_Outside_Mean`, `DFInOut` | 컨트롤 타이어 대비 코너 탈출 시 Inside/Outside 횡방향 이탈 거리(m) 및 데이터프레임 |
| **합계** | **60** | **WetHD 원본 산출물(sample_handling_raw.pkl, total.pkl)과 100.0% 완전 일치** | **단일 타이어 54종 + 프로젝트 6종** |

### 7.2. 프로세스 기반 7대 통합 대시보드 및 온디맨드 트랙맵 체계

| 대시보드 명칭 | 패널 구성 | 디폴트 크기 (`size`) | 주요 시각화 구성 및 핵심 강조 내용 |
| :--- | :---: | :---: | :--- |
| **`plot.lap_times()`** | 2 × 2 | `[12.0, 7.5]` | 1. 궤적/직진분할 ➔ 2. 랩별 신호 오버랩 ➔ 3. 랩 시퀀스 ➔ **4. [핵심] 랩타임 바 + 직진비율(`StraightRatio`) 요약 박스** |
| 🌟 **`plot.acceleration_track_map()`** | 1 × 1 | `[10.0, 7.5]` | **[온디맨드 전용] 다중 랩 공간 보간 기반 트랙 위치별 평균 가속도(종/횡/합성 g) 연속 컬러맵 히트맵 및 컬러바** |
| **`plot.steering_delay()`** | 2 × 2 | `[12.0, 7.5]` | 1. 원신호/1차미분 ➔ 2. 영점교차 KDE (전체 딜레이 포함) ➔ 3. 미분피크 KDE (전체 딜레이 포함) ➔ **4. [핵심] $A_y$ + Yaw 누적(Stacked) 바 차트 ({ms}ms ({pct}%), Total ms 표기)** |
| **`plot.course_in_out()`** | 2 × 2 | `[12.0, 7.5]` | 1. 조향속도 KDE ➔ 2. 시계열 In/Out ➔ 3. GPS In/Out ➔ **4. [핵심] In/Out 피크그립 및 언더스티어 구배 비교** |
| **`plot.understeer_curve()`** | 2 × 2 | `[12.5, 7.5]` | 1. 슬립 영점오프셋 ➔ 2. 구배 KDE ➔ 3. 4분면 거동 ➔ **4. [핵심] Pacejka MF 피팅 커브 (K_us 및 포화각도)** |
| **`plot.yaw_dynamics()`** | 2 × 3 | `[15.0, 9.5]` | 1. SWA vs Yaw 리사주 루프 ➔ 2. 횡G 대 요게인 및 저/고G 밸런스(구 vehicle_balance) ➔ 3. 시그모이드 선회밸런스(US/OS, 구 vehicle_balance) ➔ 4. 부호 복원 모델오차 S-커브 ($r_{\text{ref}}-r=-\dot{\beta}$) ➔ 5. 차속 정규화 요게인 피팅 ➔ **6. [핵심] 4사분면 요안정성 위상평면 ($A_y \text{ vs } r$, 2D 대역폭 면적)** |
| **`plot.friction_circle()`** | 1 × 2 | `[12.0, 5.5]` | 1. 코너 섹션별 피크 그립 ➔ **2. [핵심] 복합 마찰원 95% 경계선(`GG_Plot`) 및 유효면적(`GG_area`)** |
| **`plot.racing_line()`** | 1 × 2 | `[12.0, 5.5]` | 1. 주행선 궤적 편차 ➔ **2. [핵심] 거리별 Signed CTE 프로파일 및 평균/최대 궤적 오차 요약 박스** |

### 7.3. 프로젝트 레벨 다중 타이어 조향 지연 종합 비교 대시보드 (`PlotterProject.steering_delay()`)

단일 타이어별 조향 지연 특성을 프로젝트 내 전체 시험 타이어(Control 타이어 포함)에 대해 1화면에서 직관적으로 대조·평가할 수 있는 2 × 2 전용 비교 대시보드입니다 (`size=[14.0, 9.0]`):

| 패널 위치 | 서브플롯 명칭 | 시각화 형태 및 핵심 내용 | 비고 |
| :---: | :--- | :--- | :--- |
| **Panel 1** | **Mean Steering Delay Breakdown** | 타이어별 평균 지연시간 누적 바 차트 ($A_y$ 하단 `#e74c3c` + Yaw 상단 `#3498db`), 내부 수치/비율% 및 상단 Total 라벨 | 타이어별 평균 조향 응답 시간 및 $A_y$/Yaw 기여율 비교 |
| **Panel 2** | **Peak (KDE) Steering Delay Breakdown** | 타이어별 최빈(KDE 피크) 지연시간 누적 바 차트, 내부 수치/비율% 및 상단 Total 라벨 | 가장 빈번하게 발생한 대표 조향 지연시간 및 비중 비교 |
| **Panel 3** | **Zero-Crossing vs Derivative Total Delay** | 타이어별 영점 교차 전체 지연(`#1abc9c`) vs 1차 미분 피크 전체 지연(`#9b59b6`) 그룹화 바 차트 | 초기 조향 시작 지연(Zero-cross)과 최대 조향 속도 지연(Derivative) 비교 |
| **Panel 4** | **Multi-Tire Total Delay Distribution** | 전 타이어 전체 지연 KDE 분포 곡선 다중 오버레이 + 타이어별 최빈 피크 다이아몬드 마커 및 범례 | 타이어 간 조향 응답 산포 폭, 왜도(Skewness), 피크 위치 직관 비교 |


---

## 🏎️ 코너 내부 주행 단계(Phase) 센서 퓨전 분할 알고리즘
- 모듈 위치: unoUtil.vehicle_test.circuit.func_phase
- 목적: 단일 코너(Section) 내부에서 운전자의 미시적인 주행 단계(Turn-In, Apex, Turn-Out)를 물리적으로 가장 정확하게 분할해 냅니다.
- 핵심 원리 (GPS-Fusion Phase):
  1. 기하학적 곡률(Geometric Curvature) 산출: 차량의 위경도 좌표를 평면 직교 좌표계로 변환한 후 2차 미분하여, 트랙 경로 자체의 순수 수학적 곡률을 계산합니다.
  2. 기하학적 In/Out 도출: 곡률이 최대 곡률의 10%를 넘어서는 지점을 수학적 코너의 시작(Geo In)과 끝(Geo Out)으로 지정하여, 직선 구간의 조타 노이즈를 1차적으로 완벽히 차단합니다.
  3. 운전자 입력 동역학 보정 (Sensor Fusion):
     - 조기 진입 (Early Turn-In) 보정: 운전자는 실제 트랙이 휘어지기 전부터 선회를 준비하며 핸들을 꺾습니다. Geo In 지점에서 과거 시간으로 역탐색하여 조향각(SWA)이 3도 이상 개입되기 시작한 시점을 실제 Turn-In으로 앞당깁니다.
     - 지연 탈출 (Late Turn-Out) 보정: 코너 탈출 후 자세 안정을 위해 핸들을 천천히 푸는 현상을 반영하여, Geo Out 지점에서 미래 시간으로 순탐색해 조향이 완전히 0이 되는 시점을 최종 Turn-Out으로 연장합니다.
  4. 에이펙스(Apex) 퓨전: 위 과정을 통해 확정된 물리적 진입/탈출 구간 안에서 기하학적 최대 곡률과 동역학적 최대 횡G/조향각을 융합하여 최종 정점을 확정합니다.

자세한 알고리즘 매뉴얼 및 한계 극복 사례는 [[2026-11-27_GPS_Fusion_Phase_알고리즘_설명서]] 백서를 참조하십시오.

---

## 🏁 8. GPS 기준 코스(Section) 분할선 및 2단계 계층형 Phase 융합 알고리즘 (v4.50)

### 8.1. 2단계 하이브리드 공간-시간 분할 아키텍처

```
[1단계: 거시 분할] GPS 위경도 궤적 ──▶ 가우시안 평활화 ──▶ 2차 미분 곡률 κ(t)
                                                                 │
┌────────────────────────────────────────────────────────────────┘
▼
트랙 기하학 곡률 임계치 판정 (κ > κ_th)
├── 🏁 Lap Start/Finish Line (출발/결승선 게이트: 빨간색 직교선)
├── 🚧 GPS Start Gate Line (코너 진입 게이트: 주황색 직교선)
└── 🚧 GPS End Gate Line (코너 탈출 게이트: 보라색 직교선)
     ▼
df['Section'] = 'Section_1', 'Section_2', ..., 'Straight'

─────────────────────────────────────────────────────────────

[2단계: 미시 분할] 확정된 GPS Section 내부 센서 퓨전 Phase 판정 (Gated Mode)
각 Section 내부 ──▶ 운전자 조타 입력(SWA, Ay) + 궤적 곡률(κ) 결합
├── CoursePhase = 1 (Turn-In Phase: 턴인 진입, 에메랄드 그린 `#00E676`)
├── CoursePhase = Apex (선회 정점: Score = w₁κ + w₂Ay + w₃V, 마젠타 스타 `#FF007F`)
└── CoursePhase = 2 (Turn-Out Phase: 탈출 가속, 일렉트릭 블루 `#00B0FF`)
```

### 8.2. GPS 게이트 라인 법선 벡터 수식
궤적 상의 임의의 점 $(x_i, y_i)$에서의 진행 접선 벡터 $T = (dx_i, dy_i)$를 정규화하여 법선 벡터 $\hat{N} = (-\hat{t}_y, \hat{t}_x)$를 도출하고, 트랙 유효 폭 $W$(24m)를 기준으로 궤적을 직교하는 게이트 선분을 생성합니다:
$$P_{\text{gate}}(t) = (x_i, y_i) \pm \frac{W}{2} \cdot \hat{N}$$

### 8.3. 글로벌 3대 시험장(PG) 실차 검증 및 보고서
- **한국 테크노링 (Technoring WHC)**: 1,594.4m, 4개 대형 GPS 섹션 분할 및 S자 시케인 In/Out 비대칭 거동 입증
- **스페인 이디아다 (IDIADA WHC)**: 2,243.6m, 초장거리 스위퍼 및 헤어핀 게이트 분할 완결
- **독일 페어츠펠트 (Pferdsfeld WHC)**: 2,168.8m, 고속 선회로 및 테크니컬 루프 게이트 분할 완결

자세한 실차 검증 및 2D 트랙 맵 분석은 [[2026-11-28_v4.50_서킷_코스_인아웃_판정_알고리즘_3대PG_GPS트랙맵_종합검증보고서]]를 참조하십시오.

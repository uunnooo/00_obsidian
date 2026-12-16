---
id: "circuit_report_index"
title: "unoUtil 서킷 및 조종안정성(Circuit) 모듈 검증 보고서 통합 색인"
type: index
category_main: 회사_업무
category_sub: unoUtil
category_detail: circuit
date: 2026-12-16
status: 완료
tags:
  - 회사_업무
  - unoUtil
  - circuit
  - handling
  - 조종안정성
  - 색인
  - MOC
---

# 🏎️ unoUtil 서킷 및 조종안정성(Circuit) 모듈 검증 보고서 통합 색인 (MOC)

> [!ABSTRACT] 📖 Circuit 엔지니어링 보고서 허브
> 본 색인은 `unoUtil.vehicle_test.circuit` 패키지의 **서킷 조종안정성 평가(WetHD 레거시 100% 호환 복원), 8대 서브 분석기 체계, 프로세스 기반 12대 통합 대시보드 및 온디맨드 GPS 가속도 히트맵 트랙맵, 순환 랩(Closed Loop Lap) 분할 정상화**에 대한 종합 기술 개발 및 실측 데이터(`sample_handling.vbo`, `Technoring 6개 타이어`) 실증 검증 보고서를 집대성한 전용 MOC입니다.

---

## 📑 모듈 검증 보고서 목록

| 번호 | 보고서 명칭 | 핵심 다룸 내용 및 실증 범위 | 작성일자 | 상태 |
| :---: | :--- | :--- | :--- :---: | :---: |
| **97** | [[2026-12-16_v4.75_서킷_조향지연_전코너_TurnIn_vs_TurnOut_사이드바이사이드_스트립플롯_표준화_종합보고서|97. 서킷 조향지연 전 코너 Turn-In vs Turn-Out 사이드 바이 사이드 스트립 플롯 표준화 종합보고서]] | • 단순 속도별 분할 차트(`20번`)의 Section A(헤어핀) 및 Section F(복합) 누락 결함 원인 규명 및 전수 824개 랩 데이터(Turn-In 310개, Turn-Out 514개) 100% 복원<br>• 한국테크노링 7개 전 코너(Sec A~G) + Overall Circuit 통합 2×4 그리드 마스터 스트립 플롯(`23_steering_delay_all_corners_in_out_strip_plot.png`) 아키텍처 완성<br>• Turn-In(진입: 실선/원형) vs Turn-Out(탈출: 빗금/다이아몬드) 1:1 사이드 바이 사이드 배치 및 IQR/중앙값 박스, T1 점선 가이드 오버레이<br>• 축 외부 음수 영역($y=-0.035, -0.075$) 분리 하단 2열 복합 라벨(`IN`/`OUT`, `n=XX`) 및 패딩 26px 부여로 데이터 포인트와 텍스트 겹침 100% 원천 차단<br>• 테크노링 6개 타이어 실측 해석: Overall 진입 응답성 T1(150ms)·T5(160ms) 우수, 탈출 수습성 T6(210ms)·T4(220ms) 우수, 고속(Sec C, E) T1(105~120ms) 압도적 1위 실증 | 2026-12-16 | ✅ 완료 |
| **96** | [[2026-12-14_v4.69_서킷_언더스티어_40퍼센트_포화점_및_코스인아웃_New3패널개편_다중랩_앙상블_보드플롯_구축_종합보고서|96. 서킷 언더스티어 40% 포화점 정합, 코스 인아웃 New 3-패널 개편, Section A 가짜 Out 박멸 및 다중 랩 앙상블 In/Out 보드 플롯 구축 종합보고서]] | • 언더스티어 커브 선형 접선 대비 40% 편차 크기 기준 포화점(`Saturation Point`) 정합 및 프로젝트 8번 차트 포화점(◆) 마커 신설<br>• 코스 인아웃 대시보드(`02_course_in_out`) 2번 승격 및 New 3-패널(상단 와이드 트랙 리본+하단 시계열/바차트) 혁신 개편<br>• Section A 초입 0.5초 가짜 Out 완전 박멸 및 100% 무-하드코딩 적응형 시케인 엔진 완성 (`func_phase.py`, `an_course_in_out.py`)<br>• 전 유효 랩(Lap 1~5) 누적 앙상블 Welch CSD 기반 코너 In vs Out 분리 정통 보드 플롯(`bode_delay_*.png`) 신규 구축<br>• 서킷 루트 35개 레거시/임시 파일 `archive/` 격리 클린업 및 C1 ➔ T1 영구 치환 | 2026-12-14 | ✅ 완료 |
| **95** | [[2026-12-08_v4.64_서킷_AnYawGainStability_5패널_선형구간표시_및_프로젝트_시그모이드_전타이어도팅_종합보고서|95. 서킷 AnYawGainStability 5패널 개편, 모델오차 선형구간 표시 및 프로젝트 시그모이드 전 타이어 도팅 종합보고서]] | • 단일 타이어 대시보드 5패널 전면 개편 (`PlotterTire.yaw_dynamics`): 서킷 고속 진입 분모($V/L$) 팽창 왜곡이 있던 정규화 요게인 패널 과감히 삭제<br>• 패널 3 Signed Model Error ($r - r_{\text{ref}} = -\dot{\beta}$) 선형 대역폭($[-A_{y,\text{lin}}, +A_{y,\text{lin}}]$) 음영 및 $\pm A_{y,\text{lin}}$ 임계선, 선형 밴드 오버레이로 타이어별 선형 한계점 및 비선형 한계 거동 가시화<br>• GridSpec(2, 3) 5패널 최적 배치: 상단 1열 (1. SWA vs Yaw, 2. Ay vs Yaw 위상평면 Y축 1:1 동기화, 3. Signed Model Error) / 하단 2열 (4. Lat Acc vs YawGain 감쇠, 5. Sigmoid Vehicle Handling Balance 2칸 와이드 확장)<br>• 프로젝트 레벨 전 타이어 동시 도팅 대시보드 구축 (`PlotterProject.balance_comparison`): 동일 이론 시그모이드 곡선 상에 프로젝트 전 타이어(C1, T2~T6) 개별 색상/마커/오차막대 도팅 및 밸런스 점수 바 차트 1화면 비교 벤치마킹 실현<br>• 한국 테크노링 실차 계측 데이터(`T5.tir`, `Technoring.pjt`) 기반 렌더링 실증 검증 완료 | 2026-12-08 | ✅ 완료 |
| **94** | [[2026-12-07_v4.62_서킷_AnYawGainStability_2x3대시보드_구조개편_TurnIn_Out_히스테리시스_분리_종합보고서|94. 서킷 AnYawGainStability 2x3 대시보드 구조 전면 개편, Turn-In vs Turn-Out 동적 히스테리시스 분리 및 넘버링 정합 종합보고서]] | • 상단 1열: 1번(SWA vs Yaw)과 2번(Ay vs Yaw 위상평면) 나란히 인접 배치 및 Y축($\pm 38^\circ/\text{s}$) 1:1 동기화로 조향 입력 $\rightarrow$ 횡가속도 발생 $\rightarrow$ 요 응답 수평적 인과관계 1:1 비교 확립<br>• 패널 5(정규화 요게인, Normalized Yaw Gain) 동일 횡가속도 내 넓은 세로 산포 물리적 원인(선회 과도응답 시간지연 및 타이어 완화길이) 규명<br>• 방안 B: Turn-In(진입, `CoursePhase == 1`, 녹색, $\approx 0.52$) vs Turn-Out(탈출, `CoursePhase == 2`, 청색, $\approx 0.46$) 동적 히스테리시스 루프 분리 산점도 및 Binned Median 트렌드 곡선 구현<br>• 2x3 대시보드 그리드 재배치 및 넘버링 연속화 (상단: 1. SWA, 2. Ay vs Yaw, 3. 정규화 요게인 / 하단: 4. 모델 오차, 5. 요게인 감쇠, 6. 시그모이드 밸런스)<br>• `plotter_tire.py` 프로덕션 코드 반영 및 `60_yaw_dynamics_dashboard.png` 볼트 동기화 완료 | 2026-12-07 | ✅ 완료 |
| **93** | [[2026-12-07_v4.61_서킷_AnYawGainStability_패널5_피팅왜곡_완전해소_및_AnGripLimit_AnRacingLine_검증완결_종합보고서|93. 서킷 AnYawGainStability 패널 5 피팅 왜곡 완전 해소 및 AnGripLimit, AnRacingLine 검증 완결 종합보고서]] | • 패널 5 정규화 요게인 고횡G 런지 왜곡 완전 해소 (`func_circuit.py`): 유효 범위($0.05 \le r_{\text{norm}} \le 1.5$) 분리 필터링, 98.5% $A_y$ 컷오프, 가우시안 평활 + 단조 PCHIP 스플라인으로 $0.535 \to 0.461$ 매끄러운 단조 포화 복원<br>• `plotter_tire.py` 내 중복 사장 코드 정리<br>• #7 `AnGripLimit` 마찰원 한계그립($2.16g$, p95 $1.08g$, 평균 $0.73g$, 면적 $1.83$) 및 #8 `AnRacingLine` 베스트랩/횡오차(평균 CTE $0.415\,\text{m}$, 최대 $2.237\,\text{m}$) 실데이터 검증 및 대시보드 렌더링 완료<br>• 서킷 8대 분석기 전수 실증 완결 및 프로젝트 레벨 통합(`VTCircuitProject`) 기반 구축 | 2026-12-07 | ✅ 완료 |
| **92** | [[2026-12-03_v4.59_서킷_분석기체계_AnYawGainStability_2x3통합대시보드_부호복원_및_WetHD동역학호환_종합보고서|92. 서킷 분석기 체계 AnYawGainStability 요 다이내믹스 2x3 통합 대시보드 구축 및 WetHD 동역학 호환성 종합보고서]] | • #6 `AnYawGainStability` 요 다이내믹스 2x3 통합 대시보드 구축 (`plotter_tire.yaw_dynamics`)<br>• 기존 별도 `vehicle_balance` (체크플롯, 시그모이드 밸런스) 2개 패널을 상단 2, 3번에 100% 통합 흡수하여 1화면 완결성 달성<br>• 이론 요오차 부호 복원 ($r_{\text{ref}} - r = -\dot{\beta}$) 및 절대값 접기 왜곡 제거, 원점 대칭 3차 S-커브 복원<br>• 4사분면 요안정성 위상평면($A_y \text{ vs } r$) 부호 복원으로 서킷 좌우 비대칭 코너링 특성 및 2D 밀도 대역폭($\text{Area} = 147.9$, $\max \|r\| = 32.5^\circ/\text{s}$) 정상 표출<br>• 레거시 Wet HD 분석기(`analysis_yawrate_gain`, `analysis_yawstability`) 1:1 비교 검증: 요스태빌리티의 원래 물리적 의미(2차원 산포 대역폭 면적) 규명 및 5번 패널 정규화 요게인 피팅 왜곡(3차 스플라인 런지 현상 vs 가우시안/감쇠 모델) 원인 분석 및 개선 완료 | 2026-12-03 | ✅ 완료 |
| **91** | [[2026-12-02_v4.58_서킷_분석기체계_AnSideSlip_조타각반영_진성슬립각_타이어커브직결_종합보고서|91. 서킷 분석기 체계 AnSideSlip 조타각 반영 진성 슬립각 및 타이어커브 직결 종합보고서]] | • 전륜 진성 타이어 슬립각 계산식 복원($\alpha_f = \delta - \theta_f = \text{VehSWA}/\text{GR} - \text{ReferSlipFront}$)으로 전륜 슬립각 물리적 동적 범위($-10^\circ \sim +10^\circ$) 정상 복원<br>• `unoUtil.curve_fit.tire_curve.cf_tire` SSOT 역밀도 가중치(`calc_bin_density_weights`) 직결로 고슬립 포화점 편중 왜곡 해소<br>• 탄성 선형 구간($\|\alpha\| \le 2.0^\circ$) Huber 정규화 피팅 적용: 전륜 강성 $K_f=0.203\text{ g/deg}$ ($C_{\alpha f}=874\text{ N/deg}$), 후륜 강성 $K_r=0.446\text{ g/deg}$ ($C_{\alpha r}=1573\text{ N/deg}$), 강성비 $K_f/K_r=0.454$로 실제 양산차 언더스티어 물리 특성 완벽 정합<br>• Pacejka 매직 포뮬러 접선 기울기 및 데이터 클라우드 원점 정합 완료 | 2026-12-02 | ✅ 완료 |
| **90** | [[2026-12-02_v4.57_서킷_분석기체계_AnSideSlip_부호형_Pacejka_S-커브_및_QSS_필터링_완결_종합보고서|90. 서킷 분석기 체계 AnSideSlip 부호형 Pacejka S-커브 및 QSS 필터링 완결 종합보고서]] | • Technoring 실측 VBO 기반 AnSideSlip 패널 4 대혁신: 1사분면 절대값 접기 탈피 ➔ 부호 보존 4사분면(-8°~+8°, -1.4g~+1.4g) 연속 S-커브 피팅<br>• 후륜 슬립각 부호 반전($\alpha_r = -\text{ReferSlipRear}$)으로 타이어 코너링 파워 양수($K_r > 0$) 및 물리적 강성비($K_f/K_r = 1.183$) 완벽 정합<br>• 준정상상태(QSS, $\|\dot{\text{SWA}}\| \le 50^\circ/\text{s}$) 2단계 레이어링(30.2% 드라이버 보타 노이즈 연무 분리 + 69.8% QSS 백본 강조)<br>• 비선형 Pacejka 4인자 ($B, C, D, E$) 피팅 및 탄성 구간($\pm 2.0^\circ$) RANSAC 선형 접선 복원 완료 | 2026-12-02 | ✅ 완료 |
| **80** | [[2026-12-01_v4.56_서킷_분석기체계_정밀검증_AnSideSlip_2x2대시보드_0.2g하드코딩제거_및_Pacejka피팅개선_종합보고서|80. 서킷 분석기 체계 정밀 검증, AnSideSlip 2x2 대시보드 고도화, 0.2g 하드코딩 제거 및 Signed Pacejka 피팅 개선 종합보고서]] | • Technoring 실측 VBO 기반 AnSideSlip 2x2 대시보드 및 산출 엔진 5대 혁신<br>• 패널 1 횡가속도 g 단위 통일, 패널 2/3 95%/5% 백분위수 라벨 직관화<br>• 0.2g 임의 하드코딩 필터 전면 철거 및 유효 코너 구간(phase='corner') 연동 동기화<br>• 전륜 슬립각 산포 원인(드라이버 보타 Sawing 및 ~200ms 위상지연) 규명<br>• 부호 보존 4사분면(-α~+α, -Ay~+Ay) Pacejka S-커브 피팅 아키텍처 및 6~8번 분석기 검증 로드맵 수립 | 2026-12-01 | ✅ 완료 |
| **70** | [[2026-11-30_v4.52_서킷_분석기체계_정밀검증_AnSteeringDelay_시각화_혁신_및_플롯넘버링표준_종합보고서|70. 서킷 분석기 8대 체계 실측 검증, AnSteeringDelay 시각화 대시보드 전면 혁신 및 플롯 표준 넘버링 종합보고서]] | • Technoring 실측 VBO 기반 8대 분석기 산출 인자 및 알고리즘 1:1 대조 검증<br>• AnSteeringDelay 3대 시각적/물리적 모순(신호 스케일 불일치, 0ms 왜곡, 단일축 Total 겹침 결함) 원인 규명 및 전면 혁신 완결<br>• SWA/Ay/YawRate 정규화(-1~+1) 위상 지연선 직관화, Total 누적 바 차트 분해, 00_~80_ 플롯 파일명 표준 넘버링 공식 확립 | 2026-11-30 | ✅ 완료 |
| **60** | [[2026-11-28_v4.50_서킷_코스_인아웃_판정_알고리즘_3대PG_GPS트랙맵_종합검증보고서|60. 서킷 코스 인아웃 판정 알고리즘 3대 PG GPS 트랙맵 종합검증보고서]] | • GPS 기준 코스 분할선 및 Turn-In vs Turn-Out 2단계 계층형 Phase 융합 알고리즘<br>• Technoring, IDIADA, Pferdsfeld 3대 PG 전수 실증 및 트랙 맵 시각화 완료 | 2026-11-28 | ✅ 완료 |
| **50** | [[2026-11-24_v4.36_서킷_조종안정성_WetHD_KDE_동적구배_물리엔진_1대1_호환_및_시각화_고도화_종합보고서|50. 서킷 조종안정성 WetHD KDE 동적구배 물리 엔진 1:1 완벽 호환 및 시각화 고도화 종합보고서]] | • WetHD analysis_gradient_v2 물리 엔진 1:1 완벽 호환(`calc_dynamic_gradients`) 및 턴인 단조 증가 구간 정밀 추출<br>• 조타 및 전/후륜 슬립 구배(`VehSWA_grad`, `ReferSlipFront_grad`, `ReferSlipRear_grad`) KDE 최빈 피크 및 신뢰 대역 산출<br>• 언더스티어 구배($K_{us}$) 및 15% 포화 조향각 탐색 엔진 정합<br>• `PlotterTire` 4대 핵심 시각화 피규어(`gradient_kde`, `understeer_curve` 축 전환, `vehicle_balance` 통계 집계 음영/평균선, `friction_circle` 4대 극치점 마커 배지) 정밀 튜닝 | 2026-11-24 | ✅ 완료 |
| **40** | [[2026-11-23_circuit_진행보고서_파이프라인안정성검증|40. circuit 모듈 파이프라인 안정성 검증 세부 진행보고서]] | • `vt_circuit` 최상위 오케스트레이터 및 하위 8대 분석기 파이프라인 무결성 검증<br>• `cKDTree` 기반 궤적 분석 시 결측치(NaN/Inf) 방어 로직 완비<br>• `normalize_circuit_time()` 내 자정 롤오버 0.001초 단위 정밀 보정으로 서킷 랩타임 오차 완전 해소 | 2026-11-23 | ✅ 완료 |
| **30** | [[2026-11-20_v2.0_circuit_고도화_세부작업보고서|30. circuit 모듈 고도화 상세 구현 작업 보고서]] | • `circuit_enhancement_plan.md` 4대 영역 1:1 대응 구현 완결<br>• `VTCircuitProject`/`VTCircuitTire` 편의 인터페이스 10종 완비 및 순환참조 방지<br>• 5대 동역학 채널 이상치 정제(`StatsParallelDF`), 전/후륜 슬립각 구배(FSG/RSG), 랩 열화 분석 복원<br>• 시각화 엔진 신규 대시보드 6종 탑재 및 Technoring 6개 타이어 실데이터 배치 검증 통과 | 2026-11-20 | ✅ 완료 |
| **매뉴얼** | [[friction_circle_fitting|복합 마찰원(GG Diagram) 95% 한계 경계선 피팅 및 면적 적분 알고리즘]] | • 2D KDE 노이즈 필터링/분위수 추출/주기적 B-스플라인 피팅 기술 상세 | 2026-11-19 | ✅ 완료 |
| **20** | [[2026-11-17_v4.23_서킷_조종안정성_모듈_전면고도화_시간축정규화_대표이벤트추출_종합검증보고서|20. 서킷 및 조종안정성 모듈 전면 고도화, 시간축(VBO 분 점프) 정규화 및 대표 조종 응답 이벤트(In/Out/Apex) 자동 추출 종합검증보고서]] | • VBO 데이터 분 점프(40.01초) 가상 시간 점프 감지 및 연속 초(Seconds) 시계열 정규화<br>• 대표 조종 응답 구간 탐색 알고리즘(조향 반전 에너지 기반 In/Out/Apex 구간 자동 추출 및 5초 구간 정밀 분석)<br>• 300ms 스무딩 미분 및 채터링 방어(`min_segment_len`) 알고리즘 탑재 및 지표 정합성 고도화 | 2026-11-17 | ✅ 완료 |
| **10** | [[2026-11-16_v4.20_서킷_조종안정성_모듈_전면고도화_60대결과인자복원_통합대시보드_순환랩분할_종합검증보고서|10. 서킷 및 조종안정성 모듈 전면 고도화, WetHD 60대 핵심 결과 인자 100% 복원, 7대 프로세스 통합 대시보드 및 순환 랩 분할 종합 검증 보고서]] | • WetHD 60대 핵심 결과 인자(단일 타이어 54종 + 프로젝트 6종) 전수 100% 복원 및 실측 수치 대조 검증<br>• 34개 난립 창 ➔ 분석기별 1-대시보드 피규어(7종) + 온디맨드 가속도 트랙맵(1종) 압축 및 화면 60~65% 최적 황금비율 정립<br>• `cKDTree` 결측치(NaN/Inf) 방어 및 궤적 선형 보간(`bfill/ffill`) 3중 방어막 완비<br>• 5.5km 가상 마진 결함 철거 및 `find_continuous_interval` 기반 순환 랩(75~78초) 분할 정상화<br>• 한국테크노링 6개 타이어 실차 시험 데이터 배치 분석 검증 완료 (Exit Code 0) | 2026-11-16 | ✅ 완료 |

---

## 🔗 상위 및 연계 문서
- 💼 **프로젝트 마스터 MOC**: [[00_unoUtil_모듈개발_대시보드]]
- 📖 **도메인 지식 사전**: [[circuit_사전]]
- 🏛️ **연계 도메인 MOC**: [[00_curve_fit_보고서_통합_색인]], [[00_response_보고서_통합_색인]], [[00_mu_drop_보고서_통합_색인]]

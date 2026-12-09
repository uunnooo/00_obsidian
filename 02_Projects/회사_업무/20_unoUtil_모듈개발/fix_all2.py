import re

file_path = r'D:\00_obsidian\02_Projects\회사_업무\20_unoUtil_모듈개발\00_unoUtil_모듈개발_대시보드.md'
with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Fix Section 1
def fix_section1(match):
    content = match.group(0)
    fixed_content = re.sub(r'\n(?!(?:\| 버전|\| :---|\| \*\*v))', '', content)
    return fixed_content

text = re.sub(r'(?s)\| 버전 \| 날짜 \|.*?(?=\n---)', fix_section1, text)

# Fix Section 2
section2_table = '''| 도메인 | 지식 사전 (Obsidian SSOT) | 핵심 아키텍처 및 역할 | 연계 공학 리소스 (04_Resources) |
| :---: | :--- | :--- | :--- |
| **🏎️ vehicle_test** | 가감속/제동 사전<br/>서킷/핸들링 사전<br/>수막시험 사전 | 실차 시험 공통 베이스(`BaseProject`/`BaseTire`), 가감속/제동 동역학, 서킷 랩/섹션 분할 및 조향 지연/CTE 분석, 횡수막/종수막 비선형 피팅 및 Plotly 인터랙티브 QC | [[30_실차_가감속_성능변화_분석_및_보정_시스템\|실차 가감속 백서]]<br/>[[24_유노유틸_파일리더_표준채널명\|표준 채널 명세서]]<br/>[[00_hydroplaning_보고서_통합_색인\|수막보고서 색인]] |
| **❄️ snow_condition** | 스노우 환경 사전 | 3D 노면 공간 보간, 1-Run 시공간 결합, 머신러닝 차분 환경 보정 | [[31_스노우_노면_디지털트윈_및_제동성능_보정_위키\|스노우 디지털트윈]] |
| **🎯 curve_fit** | 커브 피팅 사전 | 3계층 메타 추정기, 에르미트 블렌딩 합성, 타이어 비선형 피팅 | [[40_비선형_회귀_메타_추정기_및_에르미트_블렌딩_아키텍처\|메타 추정기]] |
| **🚀 file_reader** | 계측 데이터 리더 사전 | VBOX, VBB, Dewesoft, CSV 이기종 통합 리더 및 표준 채널 정규화 | [[24_유노유틸_파일리더_표준채널명\|표준 채널 명세서]] |
| **📶 signal_process** | 신호처리 사전 | Zero-Phase 필터, 1D 웨이블렛 디노이징, 가감속 속도 구간 분할 | [[10_Zero_Phase_필터링_및_위상지연_극복_공학\|Zero-Phase 필터]] |
| **🎨 graphics** | 그래픽스 시각화 사전 | 비차단(Non-blocking) 고속 렌더링, 표준 테마, GUI 커서 컨트롤 | [[50_Matplotlib_시각화_무중단_개발_표준\|시각화 무중단 표준]] |
| **📐 models** | 공학 수식 모델 사전 | Pacejka MF, 2-DoF 평면 자전거 모델 순수 지배 수식 SSOT | [[12_차량_시스템_제동성능과_마찰계수_상관관계\|Pacejka 수식]] |
| **📊 statistics** | 측정불확도 사전 | ISO GUM 측정불확도 자동 평가 엔진, 자유도 및 파레토 분석 | [[10_측정불확도_완벽_이론_및_수학적_유도_가이드\|측정불확도 이론]] |
| **🛠️ utils / logger** | 로거 및 유틸 사전 | 싱글톤 멀티 스트림 로거(`LOGGER`), 깜빡임 없는 프로그레스 바 | [[20_엔터프라이즈_계층형_로깅_및_무중단_시각화_패턴\|계층형 로깅]] |
| **🛰️ gps** | GPS 측지 좌표 사전 | WGS84 지구 타원체 평면 직각 데카르트(XY, m) 정밀 투영 엔진 | [[20_VBOX_계측_데이터_규격_및_GPS좌표계\|VBOX GPS 규격]] |
| **🗄️ database** | 사내 DB 연동 사전 | 사내 PLM/DW 연동, 의뢰번호 기반 타이어 스펙 자동 병합 | [[10_회사_DB_사용_매뉴얼\|회사 DB 매뉴얼]] |
| **🤖 ai** | 인공지능 최적화 사전 | 베이지안/그리드 목적함수 최소화(`fit_minimize`), 신경망 피팅 | [[32_서포트_벡터_머신_및_회귀(SVM_SVR)_원리와_하이퍼파라미터_가이드\|SVR 가이드]] |'''

text = re.sub(r'(?s)\|          도메인           \|.*?\|       \*\*🤖 ai\*\*        \|.*?\|', section2_table, text)

# Fix blockquote tables
def fix_blockquote_tables(match):
    content = match.group(0)
    fixed = re.sub(r'\n(?!(?:> \||> \s*$|> \s*<))', ' ', content)
    return fixed

text = re.sub(r'(?s)> \| 모듈 / 서브패키지 \|.*?(?=\n\n|\n---)', fix_blockquote_tables, text)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)

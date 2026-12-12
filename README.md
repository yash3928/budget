# 예산 집행 관리 시스템 - Firebase 공동 사용 버전

## 구성
- `index.html`: Firebase Firestore 실시간 공동 저장 버전
- 기존 Phase 7의 예산 계정, 연간 예산, SAP 월별 사용액, 예상 지출, 백업/복원 기능 유지
- Firestore 문서 경로: `budgetData/main`
- Firebase 프로젝트: `budget-9658c`

## 배포
1. GitHub Pages 저장소에서 기존 `index.html`을 백업합니다.
2. 이 패키지의 `index.html`을 저장소의 기존 `index.html`과 교체합니다.
3. GitHub Pages 배포가 완료된 뒤 웹사이트를 열어 상단 상태가 `실시간 공동 저장 연결됨`인지 확인합니다.
4. 기존 브라우저에만 저장되어 있던 데이터는 최초 연결 시 Firestore 문서가 비어 있으면 자동으로 이전합니다. 다른 기기에서 기존 데이터가 있다면 먼저 백업 파일로 보관하세요.

## 주의
- 이 버전은 Firebase Authentication 없이 공개 읽기/쓰기 규칙을 사용합니다. 웹사이트 주소를 모르는 사람도 Firestore의 `budgetData` 경로를 직접 호출할 수 있으므로 민감한 자료를 저장하지 마세요.
- Firestore 사용량에 따라 요금이 발생할 수 있습니다. Firebase Console에서 사용량과 예산 알림을 설정하세요.
- 동일한 데이터 항목을 여러 사용자가 동시에 수정하면 마지막 저장 값이 적용될 수 있습니다. 서로 다른 SAP 월/계정 및 예상 지출 항목은 가능한 범위에서 병합됩니다.
- 운영 전 실제 데이터가 아닌 테스트 데이터로 여러 기기에서 등록/수정/삭제 및 백업/복원을 확인하세요.

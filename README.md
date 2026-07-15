# PoC2. 데이터 영속성 처리

`PoC2_DataPersistence.md`에 정의된 미션 1(데이터 영속성 처리) PoC 구현입니다.
시료(Sample)를 JSON 파일에 저장하여 애플리케이션을 다시 실행해도 데이터가 유지되도록 했습니다.

## 구성

- JSON 파일 기반 영속성 (`data/samples.json`)
- CLI 메뉴를 통한 시료 CRUD (등록 / 조회 / 검색 / 수정 / 삭제)

## 프로젝트 구조

```
main.py                       # 실행 진입점
sample_manager/
  models.py                   # Sample 데이터 모델
  repository.py               # JSON 파일 load/save 및 CRUD 로직
  cli.py                      # CLI 메뉴
tests/
  test_repository.py          # CRUD 및 영속성(재시작 후 유지) 테스트
data/
  samples.json                # 실행 시 자동 생성되는 데이터 파일 (git 미추적)
```

## 실행 방법

```bash
python main.py
```

메뉴에서 번호를 입력해 시료를 등록/조회/검색/수정/삭제할 수 있습니다.
등록한 데이터는 `data/samples.json`에 저장되며, 프로그램을 종료하고 다시 실행해도 그대로 남아 있습니다.

## 테스트 실행

```bash
python -m unittest discover -s tests -v
```

`SampleRepository`의 CRUD 동작과, 같은 파일로 새 리포지토리 인스턴스를 생성했을 때
데이터가 복원되는지(영속성)를 함께 검증합니다.

## 시료(Sample) 속성

| 속성 | 설명 |
|---|---|
| sample_id | 시료 ID |
| name | 이름 |
| avg_production_time | 평균 생산시간 |
| yield_rate | 수율 (정상 생산 시료 / 총 생산 시료) |
| stock_quantity | 현재 재고 수량 |

## 범위

이 PoC는 미션 1(데이터 영속성 처리)에 해당하는 시료 CRUD만 다룹니다.
주문/생산라인/출고 등 스펙의 나머지 도메인 로직은 포함하지 않습니다.

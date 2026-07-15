from sample_manager.models import Sample
from sample_manager.repository import (
    DuplicateSampleError,
    SampleNotFoundError,
    SampleRepository,
)

MENU = """
==== 시료 관리 ====
1. 시료 등록
2. 시료 조회
3. 시료 검색
4. 시료 수정
5. 시료 삭제
0. 종료
"""


def print_sample(sample: Sample):
    print(
        f"- [{sample.sample_id}] {sample.name} | 평균 생산시간: {sample.avg_production_time} "
        f"| 수율: {sample.yield_rate} | 재고: {sample.stock_quantity}"
    )


def register_sample(repo: SampleRepository):
    sample_id = input("시료 ID: ").strip()
    name = input("이름: ").strip()
    try:
        avg_production_time = float(input("평균 생산시간: ").strip())
        yield_rate = float(input("수율: ").strip())
    except ValueError:
        print("숫자 형식이 올바르지 않습니다.")
        return

    sample = Sample(
        sample_id=sample_id,
        name=name,
        avg_production_time=avg_production_time,
        yield_rate=yield_rate,
    )
    try:
        repo.create(sample)
        print("시료가 등록되었습니다.")
    except DuplicateSampleError as e:
        print(e)


def list_samples(repo: SampleRepository):
    samples = repo.list_all()
    if not samples:
        print("등록된 시료가 없습니다.")
        return
    for sample in samples:
        print_sample(sample)


def search_samples(repo: SampleRepository):
    keyword = input("검색할 이름 키워드: ").strip()
    results = repo.search_by_name(keyword)
    if not results:
        print("검색 결과가 없습니다.")
        return
    for sample in results:
        print_sample(sample)


def update_sample(repo: SampleRepository):
    sample_id = input("수정할 시료 ID: ").strip()
    try:
        repo.get(sample_id)
    except SampleNotFoundError as e:
        print(e)
        return

    print("변경하지 않을 값은 빈 값으로 두고 Enter를 누르세요.")
    name = input("이름: ").strip()
    avg_production_time_raw = input("평균 생산시간: ").strip()
    yield_rate_raw = input("수율: ").strip()
    stock_quantity_raw = input("재고 수량: ").strip()

    changes = {}
    if name:
        changes["name"] = name
    try:
        if avg_production_time_raw:
            changes["avg_production_time"] = float(avg_production_time_raw)
        if yield_rate_raw:
            changes["yield_rate"] = float(yield_rate_raw)
        if stock_quantity_raw:
            changes["stock_quantity"] = int(stock_quantity_raw)
    except ValueError:
        print("숫자 형식이 올바르지 않습니다.")
        return

    repo.update(sample_id, **changes)
    print("시료가 수정되었습니다.")


def delete_sample(repo: SampleRepository):
    sample_id = input("삭제할 시료 ID: ").strip()
    try:
        repo.delete(sample_id)
        print("시료가 삭제되었습니다.")
    except SampleNotFoundError as e:
        print(e)


def run():
    repo = SampleRepository()
    actions = {
        "1": register_sample,
        "2": list_samples,
        "3": search_samples,
        "4": update_sample,
        "5": delete_sample,
    }

    while True:
        print(MENU)
        choice = input("메뉴 선택: ").strip()
        if choice == "0":
            print("종료합니다.")
            break
        action = actions.get(choice)
        if action is None:
            print("올바른 메뉴 번호를 입력하세요.")
            continue
        action(repo)

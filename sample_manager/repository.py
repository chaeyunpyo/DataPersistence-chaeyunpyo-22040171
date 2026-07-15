import json
from pathlib import Path

from sample_manager.models import Sample

DEFAULT_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "samples.json"


class DuplicateSampleError(Exception):
    pass


class SampleNotFoundError(Exception):
    pass


class SampleRepository:
    """JSON 파일을 저장소로 사용하는 Sample CRUD 리포지토리."""

    def __init__(self, data_path: Path = DEFAULT_DATA_PATH):
        self.data_path = Path(data_path)
        self._samples = {}
        self._load()

    def _load(self):
        if not self.data_path.exists():
            self._samples = {}
            return
        with open(self.data_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self._samples = {item["sample_id"]: Sample.from_dict(item) for item in raw}

    def _save(self):
        self.data_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.data_path, "w", encoding="utf-8") as f:
            json.dump([s.to_dict() for s in self._samples.values()], f, ensure_ascii=False, indent=2)

    def create(self, sample: Sample) -> Sample:
        if sample.sample_id in self._samples:
            raise DuplicateSampleError(f"이미 존재하는 시료 ID입니다: {sample.sample_id}")
        self._samples[sample.sample_id] = sample
        self._save()
        return sample

    def get(self, sample_id: str) -> Sample:
        if sample_id not in self._samples:
            raise SampleNotFoundError(f"시료를 찾을 수 없습니다: {sample_id}")
        return self._samples[sample_id]

    def list_all(self):
        return list(self._samples.values())

    def search_by_name(self, keyword: str):
        keyword = keyword.lower()
        return [s for s in self._samples.values() if keyword in s.name.lower()]

    def update(self, sample_id: str, **changes) -> Sample:
        sample = self.get(sample_id)
        for key, value in changes.items():
            if value is not None and hasattr(sample, key):
                setattr(sample, key, value)
        self._save()
        return sample

    def delete(self, sample_id: str):
        if sample_id not in self._samples:
            raise SampleNotFoundError(f"시료를 찾을 수 없습니다: {sample_id}")
        del self._samples[sample_id]
        self._save()

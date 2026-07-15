import tempfile
import unittest
from pathlib import Path

from sample_manager.models import Sample
from sample_manager.repository import (
    DuplicateSampleError,
    SampleNotFoundError,
    SampleRepository,
)


class SampleRepositoryTest(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.data_path = Path(self.tmp_dir.name) / "samples.json"

    def tearDown(self):
        self.tmp_dir.cleanup()

    def make_sample(self, sample_id="S001", name="Glucose"):
        return Sample(
            sample_id=sample_id,
            name=name,
            avg_production_time=10.0,
            yield_rate=0.9,
        )

    def test_create_and_get(self):
        repo = SampleRepository(self.data_path)
        repo.create(self.make_sample())

        sample = repo.get("S001")
        self.assertEqual(sample.name, "Glucose")

    def test_create_duplicate_raises(self):
        repo = SampleRepository(self.data_path)
        repo.create(self.make_sample())

        with self.assertRaises(DuplicateSampleError):
            repo.create(self.make_sample())

    def test_get_missing_raises(self):
        repo = SampleRepository(self.data_path)

        with self.assertRaises(SampleNotFoundError):
            repo.get("missing")

    def test_list_all(self):
        repo = SampleRepository(self.data_path)
        repo.create(self.make_sample("S001", "Glucose"))
        repo.create(self.make_sample("S002", "Fructose"))

        self.assertEqual(len(repo.list_all()), 2)

    def test_search_by_name(self):
        repo = SampleRepository(self.data_path)
        repo.create(self.make_sample("S001", "Glucose"))
        repo.create(self.make_sample("S002", "Fructose"))

        results = repo.search_by_name("gluc")
        self.assertEqual([s.sample_id for s in results], ["S001"])

    def test_update(self):
        repo = SampleRepository(self.data_path)
        repo.create(self.make_sample())

        updated = repo.update("S001", stock_quantity=5, yield_rate=0.95)
        self.assertEqual(updated.stock_quantity, 5)
        self.assertEqual(updated.yield_rate, 0.95)

    def test_update_missing_raises(self):
        repo = SampleRepository(self.data_path)

        with self.assertRaises(SampleNotFoundError):
            repo.update("missing", name="x")

    def test_delete(self):
        repo = SampleRepository(self.data_path)
        repo.create(self.make_sample())

        repo.delete("S001")
        self.assertEqual(repo.list_all(), [])

    def test_delete_missing_raises(self):
        repo = SampleRepository(self.data_path)

        with self.assertRaises(SampleNotFoundError):
            repo.delete("missing")

    def test_data_persists_across_new_repository_instances(self):
        repo = SampleRepository(self.data_path)
        repo.create(self.make_sample())
        repo.update("S001", stock_quantity=3)

        # 새 인스턴스 생성 = 프로세스 재시작을 시뮬레이션
        restarted_repo = SampleRepository(self.data_path)
        sample = restarted_repo.get("S001")

        self.assertEqual(sample.name, "Glucose")
        self.assertEqual(sample.stock_quantity, 3)


if __name__ == "__main__":
    unittest.main()

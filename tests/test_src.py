"""
Unit tests for data loading and vectorized statistical utilities in src/.
"""

import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from src.data_loader import PROJECT_ROOT, get_data_path, load_spotify_data
from src.utils import (
    bootstrap_mean_diff_ci,
    calculate_cohen_d,
    classify_russell_mood,
    compute_centroid_metrics,
    group_centroid_distances,
    knn_label_purity,
    knn_neighbor_indices,
    neighbor_mixing_lift,
    count_iqr_outliers,
    parse_release_year,
    print_row_count_change,
    standardize_matrix,
    subgroup_accuracy_table,
    track_level_hit_rate,
)


class TestDataLoader(unittest.TestCase):
    def test_get_data_path_anchors_to_repo_root(self):
        resolved = get_data_path("data/raw/spotify_songs.csv")
        self.assertEqual(resolved, PROJECT_ROOT / "data/raw/spotify_songs.csv")

    def test_load_spotify_data_missing_raises(self):
        with self.assertRaises(FileNotFoundError):
            load_spotify_data("data/raw/__missing_file__.csv", auto_download=False)

    def test_load_spotify_data_empty_csv_raises(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "empty.csv"
            csv_path.write_text("track_id,track_name\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_spotify_data(str(csv_path), auto_download=False)


class TestUtils(unittest.TestCase):
    def test_parse_release_year_mixed_formats(self):
        dates = pd.Series(["2019-06-14", "1985-11", "1970"])
        years = parse_release_year(dates)
        self.assertListEqual(years.tolist(), [2019, 1985, 1970])

    def test_parse_release_year_invalid_raises(self):
        with self.assertRaises(ValueError):
            parse_release_year(pd.Series(["abcd-01-01"]))

    def test_count_iqr_outliers(self):
        s = pd.Series([10.0, 12.0, 13.0, 14.0, 15.0, 100.0, np.nan])
        res = count_iqr_outliers(s, k=1.5)
        self.assertEqual(res["n_low"], 0)
        self.assertEqual(res["n_high"], 1)
        self.assertEqual(res["n_outliers"], 1)
        self.assertAlmostEqual(res["pct_outliers"], 100.0 / 6.0)

    def test_classify_russell_mood_all_quadrants(self):
        energy = pd.Series([0.8, 0.8, 0.2, 0.2])
        valence = pd.Series([0.8, 0.2, 0.2, 0.8])
        quads = classify_russell_mood(energy, valence)
        self.assertListEqual(
            quads.tolist(),
            [
                "Q1: Exuberant (Vui sướng)",
                "Q2: Intense (Dữ dội)",
                "Q3: Depressing (Trầm buồn)",
                "Q4: Chill (Thư thái)",
            ],
        )

    def test_standardize_matrix_and_zero_std_guard(self):
        df = pd.DataFrame({"a": [0.0, 2.0, 4.0], "b": [10.0, 20.0, 30.0]})
        z = standardize_matrix(df, ["a", "b"])
        self.assertTrue(np.allclose(z.mean(axis=0), 0.0))
        self.assertTrue(np.allclose(z.std(axis=0), 1.0))

        df_const = pd.DataFrame({"a": [1.0, 1.0, 1.0]})
        with self.assertRaises(ValueError):
            standardize_matrix(df_const, ["a"])

    def test_compute_centroid_metrics_including_zero_norm(self):
        X = np.array([[1.0, 0.0], [0.0, 1.0], [0.0, 0.0]])
        centroid = np.array([1.0, 0.0])
        dist, cos = compute_centroid_metrics(X, centroid)
        self.assertTrue(np.allclose(dist, [0.0, np.sqrt(2.0), 1.0]))
        self.assertAlmostEqual(cos[0], 1.0)
        self.assertAlmostEqual(cos[1], 0.0)
        self.assertTrue(np.isnan(cos[2]))

    def test_cohen_d_and_bootstrap_ci(self):
        x = pd.Series([10.0, 12.0, 14.0, 16.0])
        y = pd.Series([2.0, 4.0, 6.0, 8.0])
        d = calculate_cohen_d(x, y)
        self.assertGreater(d, 2.0)

        lo1, hi1 = bootstrap_mean_diff_ci(x, y, n_boot=300, random_state=42, chunk_size=100)
        lo2, hi2 = bootstrap_mean_diff_ci(x, y, n_boot=300, random_state=42, chunk_size=100)
        self.assertEqual((lo1, hi1), (lo2, hi2))
        self.assertLess(lo1, 8.0)
        self.assertGreater(hi1, 8.0)

    def test_print_row_count_change_runs(self):
        df_b = pd.DataFrame({"x": [1, 2, 3, 4]})
        df_a = pd.DataFrame({"x": [1, 2]})
        print_row_count_change(df_b, df_a, "UnitCheck")

    def test_track_level_hit_rate_counts_any_matching_genre(self):
        # Track A appears with 2 genres (pop, rap) and is predicted "rap" on both
        # rows -> 1 of 2 rows correct, but the track counts as a hit.
        track_ids = pd.Series(["A", "A", "B", "C"])
        y_true = pd.Series(["pop", "rap", "rock", "edm"])
        y_pred = pd.Series(["rap", "rap", "rock", "pop"])
        self.assertAlmostEqual(track_level_hit_rate(track_ids, y_true, y_pred), 2.0 / 3.0)
        with self.assertRaises(ValueError):
            track_level_hit_rate(pd.Series([], dtype=str), pd.Series([], dtype=str), pd.Series([], dtype=str))

    def test_subgroup_accuracy_table_sorted_and_filtered(self):
        df = pd.DataFrame({
            "grp": ["a", "a", "b", "b", "b", "c"],
            "y_true": [1, 1, 1, 0, 1, 1],
            "y_pred": [1, 0, 1, 0, 1, 0],
        })
        table = subgroup_accuracy_table(df, "grp", min_n=2)
        self.assertListEqual(table["grp"].tolist(), ["a", "b"])
        self.assertListEqual(table["n"].tolist(), [2, 3])
        self.assertTrue(np.allclose(table["accuracy"], [0.5, 1.0]))


    def test_group_centroid_distances(self):
        X = np.array([[0.0, 0.0], [2.0, 0.0], [10.0, 10.0]])
        cents, D = group_centroid_distances(X, ["a", "a", "b"], ["a", "b"])
        np.testing.assert_allclose(cents, [[1.0, 0.0], [10.0, 10.0]])
        np.testing.assert_allclose(D[:, 0], [1.0, 1.0, np.sqrt(81 + 100)])
        self.assertAlmostEqual(D[2, 1], 0.0)
        with self.assertRaises(ValueError):
            group_centroid_distances(X, ["a", "a", "c"], ["a", "b"])

    def test_knn_excludes_same_id_and_purity(self):
        # Rows 0 and 1 are the same track (identical features) under 2 labels.
        X = np.array([[0.0], [0.0], [0.1], [5.0], [5.1]])
        ids = ["t1", "t1", "t2", "t3", "t4"]
        labels = np.array(["pop", "rap", "pop", "rock", "rock"])
        nb = knn_neighbor_indices(X, ids, k=1)
        self.assertEqual(nb[0, 0], 2)  # twin row 1 skipped, nearest other track is row 2
        self.assertEqual(nb[1, 0], 2)
        self.assertEqual(nb[3, 0], 4)
        np.testing.assert_allclose(knn_label_purity(labels, nb), [1, 0, 0, 1, 1])

    def test_neighbor_mixing_lift_symmetric(self):
        labels = np.array(["a", "a", "b", "b"])
        nb = np.array([[1], [0], [3], [2]])  # every row's neighbour shares its label
        lift = neighbor_mixing_lift(labels, nb, ["a", "b"])
        np.testing.assert_allclose(lift.to_numpy(), [[2.0, 0.0], [0.0, 2.0]])


if __name__ == "__main__":
    unittest.main()

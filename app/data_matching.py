
import numpy as np
import pandas as pd


SUPPORTED_AGGREGATIONS = [
    "sum",
    "mean",
    "median",
    "min",
    "max",
    "first"
]


def detect_common_columns(df1, df2):
    """Mendeteksi nama kolom yang sama pada kedua dataset."""
    return [
        col for col in df1.columns
        if col in df2.columns
    ]


def detect_key_candidates(df1, df2):
    """
    Mendeteksi kandidat key berdasarkan:
    - Kolom tersedia pada kedua dataset.
    - Nilai key tidak kosong.
    - Tingkat keunikan tinggi pada minimal satu dataset.
    - Memiliki nilai yang cocok antar dataset.
    """

    candidates = []

    for col in detect_common_columns(df1, df2):
        key1 = df1[col].astype("string").str.strip()
        key2 = df2[col].astype("string").str.strip()

        key1 = key1.replace("", pd.NA).dropna()
        key2 = key2.replace("", pd.NA).dropna()

        if len(key1) == 0 or len(key2) == 0:
            continue

        unique_ratio1 = key1.nunique() / len(key1)
        unique_ratio2 = key2.nunique() / len(key2)

        overlap = len(set(key1) & set(key2))
        min_unique = min(key1.nunique(), key2.nunique())

        overlap_ratio = overlap / min_unique if min_unique else 0

        if (
            max(unique_ratio1, unique_ratio2) >= 0.8
            and overlap_ratio >= 0.5
        ):
            candidates.append(col)

    return candidates


def _prepare_data(
    df,
    key,
    value_column,
    aggregation,
    dataset_name
):
    """Membersihkan dan mengagregasi satu dataset."""

    if key not in df.columns:
        raise ValueError(f"Kolom key {key} tidak ditemukan.")

    if value_column not in df.columns:
        raise ValueError(
            f"Kolom {value_column} tidak ditemukan."
        )

    if (
        aggregation is not None
        and aggregation not in SUPPORTED_AGGREGATIONS
    ):
         raise ValueError("Metode agregasi tidak valid.")

    data = df[[key, value_column]].copy()

    data.columns = ["_key", "value"]

    data["_key"] = (
        data["_key"]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
    )

    data["value"] = pd.to_numeric(
        data["value"],
        errors="coerce"
    )
    # Infinity bukan nilai yang dapat digunakan dalam korelasi atau agregasi.
    data["value"] = data["value"].replace([np.inf, -np.inf], np.nan)

    original_rows = len(data)

    data = data.dropna(subset=["_key", "value"])

    valid_rows = len(data)

    duplicate_rows = int(
        data["_key"].duplicated(keep=False).sum()
    )

    if data.empty:
        raise ValueError(
            f"{dataset_name} tidak memiliki data valid."
        )

    # Jangan mengagregasi secara otomatis
    # jika key duplikat dan metode belum ditentukan.
    if data["_key"].duplicated().any():
        if aggregation is None:
            raise ValueError(
                f"{dataset_name} memiliki key duplikat. "
                "Tentukan metode agregasi terlebih dahulu."
            )

        data = data.groupby(
            "_key",
            as_index=False
        )["value"].agg(aggregation)

    else:
        data = data.rename(columns={"value": "value"})

    return data, {
        "original_rows": original_rows,
        "valid_rows": valid_rows,
        "duplicate_rows": duplicate_rows,
        "unique_keys": data["_key"].nunique()
    }


def match_datasets(
    df1,
    df2,
    key1,
    key2,
    column_x,
    column_y,
    aggregation_x=None,
    aggregation_y=None
):
    """
    Mencocokkan dua dataset berdasarkan key.

    Agregasi Data 1 dan Data 2 ditentukan secara terpisah.
    """

    left, info1 = _prepare_data(
        df1,
        key1,
        column_x,
        aggregation_x,
        "Data 1"
    )

    right, info2 = _prepare_data(
        df2,
        key2,
        column_y,
        aggregation_y,
        "Data 2"
    )

    left = left.rename(columns={"value": "x"})
    right = right.rename(columns={"value": "y"})

    # Inner join hanya mengambil key yang cocok.
    merged = pd.merge(
        left,
        right,
        on="_key",
        how="inner",
        validate="one_to_one"
    )

    keys1 = set(left["_key"])
    keys2 = set(right["_key"])
    matched_keys = set(merged["_key"])

    diagnostics = {
        "rows_data1": info1["original_rows"],
        "rows_data2": info2["original_rows"],
        "valid_rows_data1": info1["valid_rows"],
        "valid_rows_data2": info2["valid_rows"],
        "duplicate_rows_data1": info1["duplicate_rows"],
        "duplicate_rows_data2": info2["duplicate_rows"],
        "matched_rows": len(merged),
        "unmatched_data1": len(keys1 - matched_keys),
        "unmatched_data2": len(keys2 - matched_keys),
    }

    return merged, diagnostics

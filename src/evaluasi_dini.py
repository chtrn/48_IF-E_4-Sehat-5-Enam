"""Evaluasi peringatan awal tahun dengan kelompok uji berpasangan."""
from pathlib import Path

import pandas as pd
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.pipeline import make_pipeline

from common import load_config, load_and_validate_data
from train import make_preprocessor, make_xy, model_defs


def hitung_peringatan(data, ambang, batas_risiko):
    aktual = data.G3 < batas_risiko
    tanda = data.prediksi < ambang
    tp = int((aktual & tanda).sum())
    fp = int((~aktual & tanda).sum())
    fn = int((aktual & ~tanda).sum())
    return dict(siswa=len(data), berisiko=tp + fn, peringatan=tp + fp,
                terdeteksi=tp, terlewat=fn, salah_peringatan=fp,
                recall=tp / (tp + fn) if tp + fn else float("nan"),
                precision=tp / (tp + fp) if tp + fp else float("nan"))


def evaluasi_dini(df, cfg):
    X, y, strata = make_xy(df, cfg)
    cv = RepeatedStratifiedKFold(n_splits=cfg["validation"]["n_splits"],
                                 n_repeats=cfg["validation"]["n_repeats"],
                                 random_state=cfg["project"]["random_seed"])
    prediksi = []
    for fold, (latih, uji) in enumerate(cv.split(X, strata)):
        for nama, idx in [("Semua", latih), ("Tanpa G3 nol", latih[y.iloc[latih].to_numpy() != 0])]:
            model = make_pipeline(make_preprocessor(X.iloc[idx]), model_defs(cfg)["Random Forest"])
            model.fit(X.iloc[idx], y.iloc[idx])
            hasil = df.iloc[uji][["school", "G3"]].copy()
            hasil["prediksi"] = model.predict(X.iloc[uji])
            hasil["latih"] = nama
            hasil["ulangan"] = 1 + fold // cfg["validation"]["n_splits"]
            prediksi.append(hasil)
    prediksi = pd.concat(prediksi)
    batas = cfg["target"]["actual_risk_threshold"]
    utama = cfg["target"]["predicted_warning_threshold"]
    rows = []
    for (nama, ulangan), data in prediksi.groupby(["latih", "ulangan"]):
        assert data.index.is_unique and len(data) == len(df)
        kelompok = {"Seluruh siswa": data, "G3 = 0": data[data.G3 == 0],
                    f"0 < G3 < {batas}": data[(data.G3 > 0) & (data.G3 < batas)]}
        kelompok.update({f"Sekolah {s}": g for s, g in data.groupby("school")})
        for grup, subset in kelompok.items():
            for ambang in sorted({10, 10.5, utama}) if grup == "Seluruh siswa" else [utama]:
                rows.append(dict(latih=nama, ulangan=ulangan, kelompok=grup, ambang=ambang,
                                 **hitung_peringatan(subset, ambang, batas)))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    config = load_config(root / "config.yaml")
    tabel = evaluasi_dini(load_and_validate_data(config, root), config)
    tabel.to_csv(root / config["outputs"]["directory"] / "evaluasi_dini.csv", index=False)

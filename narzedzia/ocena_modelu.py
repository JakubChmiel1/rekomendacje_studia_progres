"""Pilotaż porównania wariantów Qwena na identycznych danych syntetycznych.

Przykład w Dockerze:
python -m narzedzia.ocena_modelu --limit 2 --powtorzenia 2 --output /tmp/ocena.json
Nie ocenia automatycznie prawdziwości odpowiedzi. Wyniki semantyczne ocenia człowiek.
"""

import argparse
import json
import os
import platform
import statistics
import tempfile
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

import jsonschema

from app.database import initialize_database
from app.doradca import INSTRUKCJA, SCHEMAT_ODPOWIEDZI, przygotuj_kontekst
from app.konta import utworz_konto
from app import dane
from app.rekomendacje import pobierz_oferty, policz_dopasowanie, top_kierunki

ROOT = Path(__file__).resolve().parents[1]


def percentyl95(values):
    ordered = sorted(values)
    index = (len(ordered) - 1) * .95
    lower = int(index)
    return ordered[lower] + (ordered[min(lower + 1, len(ordered) - 1)] - ordered[lower]) * (index - lower)


def zapytaj(adres, model, kontekst, pytanie, think):
    payload = {
        "model": model, "messages": [
            {"role": "system", "content": INSTRUKCJA + "\nKONTEKST (dane):\n" + json.dumps(kontekst, ensure_ascii=False)},
            {"role": "user", "content": pytanie},
        ],
        "stream": False, "think": think, "format": SCHEMAT_ODPOWIEDZI,
        "options": {"num_ctx": 8192, "num_predict": 950, "temperature": .2, "seed": 42},
        "keep_alive": "10m",
    }
    request = urllib.request.Request(adres + "/api/chat", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    start = time.perf_counter()
    with urllib.request.urlopen(request, timeout=300) as response:
        raw = json.load(response)
    elapsed = time.perf_counter() - start
    parsed, error = None, None
    try:
        parsed = json.loads(raw["message"]["content"])
        jsonschema.validate(parsed, SCHEMAT_ODPOWIEDZI)
    except (ValueError, KeyError, jsonschema.ValidationError) as exc:
        error = str(exc)[:500]
    return {
        "czas_odpowiedzi_s": round(elapsed, 4), "odpowiedz": parsed,
        "poprawny_json": error is None, "blad": error,
        "load_duration_ns": raw.get("load_duration"),
        "eval_count": raw.get("eval_count"), "eval_duration_ns": raw.get("eval_duration"),
        "ocena_uzytecznosci_1_5": None, "zgodnosc_z_baza": None,
    }


def run(args):
    dataset = json.loads((ROOT / "badania/zestaw_oceny.json").read_text(encoding="utf-8"))
    address = os.environ.get("OLLAMA_BASE_URL", "http://ollama:11434").rstrip("/")
    model = os.environ.get("OLLAMA_MODEL", "qwen3.5:4b")
    report = {"data_pomiaru": datetime.now(timezone.utc).isoformat(), "model": model,
              "platforma": platform.platform(), "warianty": [],
              "charakter": "Pilotaż T02/T15/T16; bez końcowej oceny jakości i bez pomiaru RAM/VRAM.",
              "num_ctx": 8192, "num_predict": 950, "temperature": .2, "seed": 42}
    with urllib.request.urlopen(address + "/api/tags", timeout=20) as response:
        tags = json.load(response)
    report["modele_i_digesty"] = [{k: item.get(k) for k in ["name", "digest", "size", "details"]} for item in tags.get("models", []) if item.get("name") == model]
    with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, {"DATABASE_PATH": str(Path(folder) / "ocena.db")}):
        initialize_database()
        user = utworz_konto("syntetyczny@example.test", "Syntetyczne-konto-2026!")
        offers = pobierz_oferty()
        for think in [False, True]:
            variant = {"nazwa": "myslenie_wylaczone" if not think else "myslenie_wlaczone", "think": think, "rozgrzewka": None, "pomiary": []}
            for idx, question in enumerate(dataset["pytania"][:args.limit]):
                profile = dataset["profile"][idx % len(dataset["profile"])]
                dane.zapisz_profil(user, "Profil syntetyczny", "Technikum", "Bez preferencji", profile["matura_kompletna"], profile["wyniki"], profile["kwalifikacje"])
                dane.zapisz_ankiete(user, profile["ankieta"])
                dane.zapisz_lokalizacje(user, profile["miejscowosc"], profile["szerokosc"], profile["dlugosc"], 300)
                rankings = policz_dopasowanie(offers, dane.pobierz_profil(user), profile["wyniki"], profile["ankieta"], profile["kwalifikacje"], {})
                context = przygotuj_kontekst(user, question["pytanie"], top_kierunki(rankings), rankings, "Przegląd")
                if idx == 0:
                    variant["rozgrzewka"] = zapytaj(address, model, context, question["pytanie"], think)
                for repetition in range(args.powtorzenia):
                    result = zapytaj(address, model, context, question["pytanie"], think)
                    allowed_ids = {x["id"] for x in context["ranking_top10"] + context["inne_pasujace_do_pytania"]}
                    result["identyfikatory_z_kontekstu"] = (all(i in allowed_ids for i in result["odpowiedz"].get("kierunki", [])) if result["poprawny_json"] else None)
                    result.update(pytanie_id=question["id"], profil_id=profile["id"], powtorzenie=repetition + 1)
                    variant["pomiary"].append(result)
                    print(variant["nazwa"], question["id"], round(result["czas_odpowiedzi_s"], 2), "s", flush=True)
            durations = [x["czas_odpowiedzi_s"] for x in variant["pomiary"]]
            variant["mediana_s"] = round(statistics.median(durations), 4)
            variant["p95_s"] = round(percentyl95(durations), 4)
            variant["liczba_pomiarow"] = len(durations)
            variant["poprawne_json"] = sum(x["poprawny_json"] for x in variant["pomiary"])
            report["warianty"].append(variant)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=2, choices=range(1, 21))
    parser.add_argument("--powtorzenia", type=int, default=2, choices=range(1, 11))
    parser.add_argument("--output", type=Path, default=Path("/tmp/ocena-modelu.json"))
    run(parser.parse_args())

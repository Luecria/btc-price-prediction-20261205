"""Predict BTC's 2026-12-06 close using fixed data as of 2026-12-04.

This transparent additive percentage model uses supplied market observations,
requires only the Python standard library, and never reads the clock or network.
It prints deterministic JSON, saves it to /output or beside this script when possible, and
prints the human-readable summary supplied in the bounty specification.
"""

import json
from pathlib import Path
import sys


ENTRY_TEXT = (
    "Bitcoin closes 6 December 2026 at $55,200. After the quantum-scare "
    "capitulation to $50,730, BTC bounced 7% to $54,382 as IBIT inflows resumed; "
    "momentum carries the recovery toward the $55,500 floor. A close back "
    "below the $52,884 realised price proves this wrong."
)


DATA = {
    "reference_price_usd": {
        "value": 53100,
        "observed_at": "2026-12-04 ~00:31 UTC",
        "pair": "BTC/USD",
        "source": "Coinbase",
    },
    "2026_12_02_close_usd": {"value": 58934.83, "source": "Binance"},
    "2026_12_03_ohlc_usd": {
        "open": 58934.83,
        "high": 59639.82,
        "low": 50989.80,
        "close": 51956.01,
        "source": "Binance",
    },
    "2026_12_03_intraday_low_usd": {
        "value": 50730,
        "context": "Lowest since 2024; separate report from Binance OHLC low",
        "source": "TradingNews",
    },
    "bounce_high_usd": {"value": 54382, "source": "TradingNews"},
    "bounce_from_low_pct": {"value": 7.2, "source": "TradingNews (approx.)"},
    "realised_price_usd": {"value": 52884, "source": "TradingNews"},
    "prior_floor_usd": {
        "value": 55501,
        "date": "2026-11-21",
        "source": "TradingNews",
    },
    "volume_24h_usd": {
        "value": 117000000000,
        "approximate": True,
        "source": "TradingNews",
    },
    "liquidations_usd": {"value": 2640000000, "source": "TradingNews"},
    "fear_and_greed_index": {
        "value": 6,
        "classification": "Extreme Fear",
        "source": "TradingNews",
    },
    "quantum_security_driver": {
        "date": "2026-12-02",
        "event": (
            "US NSA urged national-security system operators to accelerate "
            "the move to post-quantum cryptography; the market interpreted "
            "the news as a quantum threat to Bitcoin."
        ),
        "source": "Finnhub / TradingNews",
    },
    "daily_selloff_pct": {
        "value": -11.6,
        "approximate": True,
        "source": "TradingNews",
    },
    "ibit_net_inflow_usd": {
        "value": 221500000,
        "date": "2026-12-02",
        "source": "TradingNews",
    },
    "ibit_prior_outflow_streak_usd": {
        "value": 4180000000,
        "context": "Record outflow streak ended by the 2 December inflow",
        "source": "TradingNews",
    },
    "all_time_high_usd": {
        "value": 126210.50,
        "date": "2025-10-06",
        "source": "TradingNews",
    },
    "below_all_time_high_pct": {
        "value": 57,
        "approximate": True,
        "source": "TradingNews",
    },
    "year_to_date_change_pct": {"value": -41.5, "source": "TradingNews"},
}

# Percentage-point adjustments to the reference price; net adjustment: +3.9%.
# A capitulation low printed and the rebound already reached roughly +7.2%.
# A partial retracement of the -11.6% drop targets the prior $55,501 floor.
MODEL = {
    "oversold_bounce": 3.2,
    # IBIT inflows resumed after the record outflow streak.
    "etf_flow": 0.6,
    # Carry some rebound momentum into the next session.
    "momentum_carry": 1.0,
    # The unresolved NSA quantum-security story limits upside.
    "quantum_fud_overhang": -0.9,
}


def compute_prediction():
    """Return the close, five-percent scenario range, direction, and change."""
    reference = DATA["reference_price_usd"]["value"]
    net = round(sum(MODEL.values()), 2)
    prediction = int(round(reference * (1 + net / 100), -2))
    range_low = int(round(prediction * 0.95, -2))
    range_high = int(round(prediction * 1.05, -2))
    return {
        "predicted_close_usd": prediction,
        "range_low_usd": range_low,
        "range_high_usd": range_high,
        "direction": "up" if prediction > reference else "down" if prediction < reference else "flat",
        "expected_change_pct": round((prediction / reference - 1) * 100, 2),
    }


def main():
    """Print and save stable, ordered JSON followed by the required summary."""
    prediction = compute_prediction()
    result = {
        "asset": "BTC",
        "target_date": "2026-12-06",
        "as_of": "2026-12-04",
        "reference_price_usd": DATA["reference_price_usd"]["value"],
        "predicted_close_usd": prediction["predicted_close_usd"],
        "range_low_usd": prediction["range_low_usd"],
        "range_high_usd": prediction["range_high_usd"],
        "direction": prediction["direction"],
        "expected_change_pct": prediction["expected_change_pct"],
        "components": MODEL,
        "data": DATA,
    }
    serialized = json.dumps(result, indent=2) + "\n"
    # Attempting the write checks writability without extra imports or races.
    for output_dir in (Path("/output"), Path(__file__).resolve().parent):
        try:
            if output_dir.is_dir():
                (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))
                (output_dir / "prediction.json").write_bytes(serialized.encode("utf-8"))
                break
        except OSError:
            # File output is optional; stdout must work on read-only filesystems.
            continue
    sys.stdout.write(serialized)
    # Print the human-readable prediction summary.
    print(
        "Prediction: BTC closes 6 December 2026 at $55,200 "
        "(range $52,400-$58,000), up ~3.95% from $53,100."
    )


if __name__ == "__main__":
    main()

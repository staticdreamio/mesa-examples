"""Regression tests for the store metrics used by the Hotelling charts."""

from .hotelling_law.agents import StoreAgent
from .hotelling_law.model import HotellingModel


def test_store_reporters_use_actual_store_ids():
    """Every store, including the last one, has its own price, share and revenue."""
    model = HotellingModel(
        n_stores=2,
        n_consumers=4,
        width=5,
        height=5,
        mode="moving_only",
        mobility_rate=0,
        consumer_preferences="price",
        rng=42,
    )
    first, last = model.agents_by_type[StoreAgent]
    first.price, last.price = 12, 8

    # The second collection includes the choices made in the first step.
    model.run_for(2)
    data = model.datacollector.get_model_vars_dataframe()
    assert data.filter(like="Store_").iloc[-1].to_dict() == {
        f"Store_{first.unique_id}_Price": 12,
        f"Store_{last.unique_id}_Price": 8,
        f"Store_{first.unique_id}_Market Share": 0,
        f"Store_{last.unique_id}_Market Share": 4,
        f"Store_{first.unique_id}_Revenue": 0,
        f"Store_{last.unique_id}_Revenue": 32,
    }

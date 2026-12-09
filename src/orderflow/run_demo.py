import os

from dbos import DBOS, DBOSConfig

from .model import Order
from .workflow import process_order  # noqa: F401  (registers the workflow)


def main() -> None:
    config = DBOSConfig(
        name="orderflow-v1",
        database_url=os.environ["DBOS_DATABASE_URL"],
    )
    DBOS(config=config)
    DBOS.launch()
    order = Order(
        order_id="order-1001",
        customer_id="cust-42",
        items=["keyboard", "wrist rest"],
        total_cents=12999,
    )
    handle = DBOS.start_workflow(process_order, order)
    print(handle.get_result())


if __name__ == "__main__":
    main()

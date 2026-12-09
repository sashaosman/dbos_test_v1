from dbos import DBOS

from .model import Order, OrderResult
from .steps import PaymentDeclined, charge_card, reserve_inventory, schedule_shipping, validate_order


@DBOS.step()
def step_validate(order: Order) -> str:
    return validate_order(order)


@DBOS.step()
def step_charge(order: Order) -> str:
    return charge_card(order)


@DBOS.step()
def step_reserve(order: Order) -> str:
    return reserve_inventory(order)


@DBOS.step()
def step_ship(order: Order) -> str:
    return schedule_shipping(order)


@DBOS.workflow()
def process_order(order: Order) -> OrderResult:
    result = OrderResult(order_id=order.order_id, status="started")
    result.steps.append(step_validate(order))
    try:
        result.steps.append(step_charge(order))
    except PaymentDeclined:
        result.status = "payment_failed"
        result.detail = "charge failed, nothing reserved or shipped"
        return result
    result.steps.append(step_reserve(order))
    result.steps.append(step_ship(order))
    result.status = "completed"
    return result

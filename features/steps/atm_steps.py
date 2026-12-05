from behave import given, when, then
from atm_system import ATM

@given("ATM 單日提款上限為 {limit:d} 元")
def step_limit(context, limit):
    context.daily_limit = limit

@given("帳戶餘額為 {balance:d} 元")
def step_balance(context, balance):
    context.atm = ATM(balance, context.daily_limit)

@when("輸入提款金額 {amount:d} 元")
def step_withdraw(context, amount):
    context.res = context.atm.withdraw(amount)

@then('結果 "{status}"，吐鈔 {cash:d} 元，餘額 {remain:d} 元')
def step_verify(context, status, cash, remain):
    assert (context.res.status, context.res.cash, context.res.remain) == (status, cash, remain)
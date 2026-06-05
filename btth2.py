atm_vault_balance = 50000000
user_account_balance = 10000000

def get_num_inp(label, is_withdrawal=False):
    while True:
        value = input(f'{label}').strip()
        if not value:
            print('Lỗi: Không được để trống!')
            continue
        if not value.replace('.', '', 1).isdigit():
            print('Lỗi: Số tiền không hợp lệ!')
            continue
        
        amount = float(value)
        if amount <= 0:
            print('Lỗi: Số tiền không hợp lệ!')
            continue
            
        if is_withdrawal and amount % 50000 != 0:
            print('Lỗi: Số tiền rút phải là bội số của 50,000')
            continue
            
        return amount

def get_str_inp(label):
    while True:
        value = input(f'{label}').strip()
        if not value:
            print('Lỗi: Không được để trống!')
            continue
        return value

def display_balances():
    print('--- SỐ DƯ TÀI KHOẢN ---')
    print(f'Tài khoản của bạn: {int(user_account_balance):,} VND')
    print(f'(Debug) Tiền mặt trong ATM: {int(atm_vault_balance):,} VND')

def deposit_money(amount):
    global user_account_balance, atm_vault_balance
    user_account_balance += amount
    atm_vault_balance += amount
    return True

def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction = amount + fee
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance, atm_vault_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    
    print('Giao dịch đang xử lý...')
    print(f'Phí giao dịch: 1,100 VND')
    print(f'Bạn đã rút thành công {int(amount_to_dispense):,} VND.')
    print(f'Số dư tài khoản còn lại: {int(user_account_balance):,} VND.')


while True:
    print('''============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================''')
    choice = get_str_inp('Vui lòng chọn giao dịch (1-4): ')
    
    match choice:
        case '1':
            display_balances()
            print()
        case '2':
            print('--- NẠP TIỀN ---')
            amount = get_num_inp('Nhập số tiền muốn nạp: ')
            if deposit_money(amount):
                print(f'Giao dịch thành công! Số dư tài khoản hiện tại: {int(user_account_balance):,} VND.')
            print()
        case '3':
            print('--- RÚT TIỀN ---')
            amount = get_num_inp('Nhập số tiền cần rút: ', is_withdrawal=True)
            status = check_withdrawal_rules(amount)
            
            if status == "INSUFFICIENT_FUNDS":
                print('Giao dịch thất bại: Tài khoản không đủ số dư (bao gồm phí).')
            elif status == "ATM_OUT_OF_CASH":
                print('Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.')
            elif status == "OK":
                fee = 1100
                total_deduction = amount + fee
                execute_withdrawal(total_deduction, amount)
            print()
        case '4':
            print('Cảm ơn quý khách đã sử dụng dịch vụ!')
            break
        case _:
            print('Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4.')
            print()
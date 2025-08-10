def enterproducts():  # function 1
    # Here we get the cashier to input all the products bought one by one
    # We store all the data info in a dictionary called "buyingData" and return it
    buyingData = {}
    while True:
        details = input("Press A to add product and Q to quit: ").upper()
        if details == 'A':
            product = input('Enter product: ')
            quantity = int(input('Enter quantity: '))
            buyingData[product] = quantity
        elif details == 'Q':
            break
        else:
            print('Please select a correct option')
    return buyingData
def getprice(product, quantity):  # function 2
    # This function returns the subtotal of a single product as per its price and quantity
    priceData = {
        'Biscuit': 3,
        'Chicken': 5,
        'Egg': 1,
        'Fish': 3,
        'Coke': 2,
        'Bread': 2,
        'Apple': 3,
        'Onion': 3
    }
    
    if product not in priceData:
        print(f"Error: {product} is not in price list.")
        return 0
    
    subtotal = priceData[product] * quantity
    print(f"{product}: ${priceData[product]} x {quantity} = ${subtotal}")
    return subtotal


def getDiscount(billAmount, membership):  # function 3
    # This function calculates and applies the discount based on membership type
    discount = 0
    if billAmount >= 25:
        if membership == 'Gold':
            billAmount *= 0.80
            discount = 20
        elif membership == 'Silver':
            billAmount *= 0.90
            discount = 10
        elif membership == 'Bronze':
            billAmount *= 0.95
            discount = 5
        print(f"{discount}% discount applied for {membership} membership. Final total: ${billAmount:.2f}")
    else:
        print('No discount on amount less than $25')
    return billAmount


def makeBill(buyingData, membership):  # function 4
    billAmount = 0
    for product, quantity in buyingData.items():
        billAmount += getprice(product, quantity)

    billAmount = getDiscount(billAmount, membership)  # Apply discount
    print(f'The final discounted amount is ${billAmount:.2f}')


# Run the program
buyingData = enterproducts()  # Get products
membership = input('Enter customer membership (Gold/Silver/Bronze/None): ').capitalize()
makeBill(buyingData, membership)  # Generate bill

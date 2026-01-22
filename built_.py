def chai_flavour(flavour="masala"):
      """return the flavour."""
      return flavour

print(chai_flavour.__doc__)
print(chai_flavour.__name__)
help(len)

def generate_bill(chai=0,samosa=0):
    """
    calculate total bill for chai and samosa

    :param chai: number of chai cups(10 rupees each)
    :param samosa: number of samosa(12 rupees each)
    :return:(total amount,thank you message)
    """
    total = chai*10 + samosa*12
    return total,"thank you for visiting chaicode.com"

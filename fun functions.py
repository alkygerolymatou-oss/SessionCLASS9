def bond_greet(name):
    """
    returnsthe bond greeting
    :param name:  tha name to use
    :return: string
    """
    return f"The name is: {name}"

def creat_bond_name(first_name, last_name="Bond"):
    """
    reurns: last name, first name
    :param first_name:
    :param last_name:
    :return:
    """
    return f"{last_name}, {first_name} {last_name}"

last_name= "gero"
first_name= "alky"
print(bond_greet(creat_bond_name(first_name, last_name)))
print(bond_greet(creat_bond_name(first_name)))



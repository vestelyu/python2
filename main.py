def add_item(lst, item):
    lst.append(item)
    return lst

def remove_item(lst, item):
    if item in lst:
        lst.remove(item)
    return lst

def show_list(lst):
    print("Current list:", lst)

if __name__ == "__main__":
    my_list = []
    add_item(my_list, "apple")
    add_item(my_list, "banana")
    remove_item(my_list, "apple")
    show_list(my_list)
a=1
b=2
c=3
d=4
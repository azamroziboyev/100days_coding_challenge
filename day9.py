auctioners = {}

def get_auctioners(auctioner_name, auctioner_bid):
    auctioners[auctioner_name] = auctioner_bid

def find_winner(participants):
    sorted_dict = dict(sorted(participants.items(), key=lambda item: item[1], reverse=True))
    first_key = next(iter(sorted_dict))
    first_value = sorted_dict[first_key]
    return f"The winner is {first_key} with a bid of ${first_value}"

while True:
    name = input("What is your name: ")
    bid = float(input("What is your bid? $"))
    get_auctioners(name, bid)

    consent = input("Are there any other bidders? Type 'yes' or 'no': ").lower()
    if consent == "no":
        print(find_winner(auctioners))
        break



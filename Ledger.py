import json

with open("Journal.json", "r") as f:
    data = json.load(f)

# make a hashmap of all the journal dr & cr names as keys. values is amount
dr_hashmap = {}
cr_hashmap = {}

for i in range(len(data["journal"])):
    if data["journal"][i]["Debit Account"] in dr_hashmap:
        dr_hashmap[data["journal"][i]["Debit Account"]].append(data["journal"][i]["Debit Amount"])
    else:
        dr_hashmap[data["journal"][i]["Debit Account"]] = [data["journal"][i]["Debit Amount"]]

for i in range(len(data["journal"])):
    if data["journal"][i]["Credit Account"] in cr_hashmap:
        cr_hashmap[data["journal"][i]["Credit Account"]].append(data["journal"][i]["Credit Amount"])
    else:
        cr_hashmap[data["journal"][i]["Credit Account"]] = [data["journal"][i]["Credit Amount"]]

print(dr_hashmap)
print(cr_hashmap)
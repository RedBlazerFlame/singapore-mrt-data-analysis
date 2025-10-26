import re
import heapq

# Reading Station Codes
station_to_codes = dict()
lowercase_station_to_codes = dict()
code_to_station = dict()

with open("stations.txt","r") as f:
    st_data = f.readlines()

    for l in st_data:
        tokens = l.split()

        codes = list(map(lambda code: code.lower(), filter(lambda token: re.match(r"(NS|EW|TE|NE|DT|CC|CE|CG)[0-9]+", token) is not None, tokens)))
        name = " ".join(filter(lambda token: re.match(r"(NS|EW|TE|NE|DT|CC|CE|CG)[0-9]+", token) is None, tokens))

        station_to_codes[name] = codes
        lowercase_station_to_codes[name.lower()] = codes

        for code in codes:
            code_to_station[code] = name

# Loading Graph Data (edges)
adj = dict()
def def_if_undef(key, myd):
    if(key not in myd):
        myd[key] = []

def make_edge(adj, u, v):
    def_if_undef(u, adj)
    def_if_undef(v, adj)
    adj[u].append(v)
    adj[v].append(u)

## Main Lines
with open("lines.txt","r") as f:
    for l in f.readlines():
        linecode, stncodes = l.split()
        stncodes = stncodes.split(",")

        n = len(stncodes)

        for i in range(n - 1):
            make_edge(adj, f"{linecode}{stncodes[i]}", f"{linecode}{stncodes[i + 1]}")

## Interchanges
with open("int.txt", "r") as f:
    for l in f.readlines():
        codes = l.strip().split(",")
        n = len(codes)

        for i in range(n - 1):
            for j in range(i + 1, n):
                make_edge(adj, codes[i], codes[j])

# Get distance of train stations using dijkstra's
def find_path(s, e, adj, station_to_codes, code_to_station):
    q = []

    prev = dict()

    vis = set()

    # final_dist = 0

    for code in station_to_codes[s]:
        heapq.heappush(q, (0, code, code))
    
    while(len(q) > 0):
        cd, code, prevcode = heapq.heappop(q)

        if(code in vis):
            continue
        vis.add(code)
        prev[code] = prevcode
        
        # Check if at end
        if(code_to_station[code] == e):
            # Reconstructing Path
            path = [code]
            while(path[-1] != prev[path[-1]]):
                path.append(prev[path[-1]])
            path = list(reversed(path))

            # Splitting Path to Same-line Stretches
            stretches = []

            code = path[0][0:2]
            
            cur_stretch = []
            for v in path:
                if(v[0:2] != code):
                    code = v[0:2]
                    stretches.append(cur_stretch)
                    cur_stretch = [v]
                else:
                    cur_stretch.append(v)
            
            stretches.append(cur_stretch)

            return cd, stretches
        
        for i in adj[code]:
            w = 1 if i[0:2] == code[0:2] else 0

            heapq.heappush(q, (cd + w, i, code))

# Getting All Stations
all_stns = list(station_to_codes.keys())

all_lowercase_stns_set = set(lowercase_station_to_codes.keys())

num_stns = len(all_stns)

# Computing the Diameter
# maxd = 0
# maxpairs = []
# maxpaths = []

# for i in range(num_stns - 1):
#     for j in range(i +1 , num_stns):
#         dist, p = find_path(all_stns[i], all_stns[j], adj, station_to_codes, code_to_station)

#         if(dist > maxd):
#             maxd = dist
#             maxpairs = [(all_stns[i], all_stns[j])]
#             maxpaths = [p]
#         elif(dist == maxd):
#             maxpairs.append((all_stns[i], all_stns[j]))
#             maxpaths.append(p)

# print(maxd)
# print(maxpairs)

# Creating a map from lowercase to uppercase stations
map_to_upper_case = dict()

for v in all_stns:
    map_to_upper_case[v.lower()] = v

# Prompting for Stations and Printing Path
stn1 = None

while(True):
    stn1 = input("Input Station 1: ").strip().lower()
    if(stn1 in all_lowercase_stns_set):
        break
    print("Error: Station Does not Exist!")

stn2 = None

while(True):
    stn2 = input("Input Station 2: ").strip().lower()
    if(stn2 in all_lowercase_stns_set):
        break
    print("Error: Station Does not Exist!")

dist, path = find_path(map_to_upper_case[stn1.lower()], map_to_upper_case[stn2.lower()], adj, station_to_codes, code_to_station)

print(f"Number of Stations: {dist + 1}")

print("Path:")

stretches = len(path)

for i in range(stretches):
    print(f"{code_to_station[path[i][0]]} ({path[i][0].upper()}) -> {code_to_station[path[i][-1]]} ({path[i][-1].upper()}) // {len(path[i])} Station{'s' if len(path[i]) != 1 else ''}")

    if(i < stretches - 1):
        print(f"Exchange {path[i][0][0:2].upper()} -> {path[i + 1][0][0:2].upper()}")
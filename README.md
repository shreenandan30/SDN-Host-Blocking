
# Dynamic Host Blocking using SDN

## Objective
This project demonstrates dynamic host blocking using Software Defined Networking (SDN).

## Tools Used
- Mininet
- POX Controller
- Python
- Ubuntu

## Working
- The controller monitors incoming packets.
- When a suspicious host is detected, it blocks that host.
- Blocking is done by installing a flow rule in the switch.

## How to Run

### Step 1: Run Controller
cd ~/pox
./pox.py openflow.of_01 block

### Step 2: Run Mininet
sudo mn --topo single,3 --controller remote

### Step 3: Test
- h1 ping h3 → works
- h2 ping h1 → blocked

## Result
The system successfully blocks suspicious hosts dynamically.

## Conclusion
This project shows how SDN can be used to improve network security.

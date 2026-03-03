# Problem: The Spectrum Hopping Path

**Time Limit:** 2.0 seconds  
**Memory Limit:** 256 megabytes  

## Description
You are an engineer at a telecommunications company. The network consists of $N$ routers and $M$ fiber optic links. Each link connects two routers $u$ and $v$ with a transmission delay $w$ and operates on a specific frequency channel $c$.

To avoid signal interference, the hardware protocol dictates that you **cannot** use two consecutive links that operate on the same frequency channel.

Find the minimum total delay to send a packet from router 1 to router $N$.

## Input
- The first line contains two integers $N$ and $M$ ($2 \le N \le 2 \cdot 10^5$, $1 \le M \le 2 \cdot 10^5$).
- The next $M$ lines each contain four integers $u_i, v_i, w_i, c_i$ ($1 \le u_i, v_i \le N, 1 \le w_i \le 10^9, 1 \le c_i \le M$), representing a link between $u_i$ and $v_i$ with delay $w_i$ and channel $c_i$. (Links are bidirectional).

## Output
- Print the minimum total delay. If router $N$ is unreachable, print -1.

## Constraints
- $N, M \le 2 \cdot 10^5$
- Weights $w_i$ are positive.
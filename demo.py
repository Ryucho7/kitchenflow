"""외부 계정이나 인프라 없이 실행하는 KitchenFlow 합성 예제다."""
from src.kitchen import *

rows=[[0,101,0,3500,1,0,0,0,0,0],[0,102,1000,8400,0,2,0,0,0,0],[0,103,2000,4800,0,0,1,0,0,0]]
for policy in ("fifo","short","deadline"):
    print(policy,schedule(rows,policy,1))

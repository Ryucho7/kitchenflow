"""카페와 식당의 조리대는 서로 독립적이다. 입력 시간과 결과 시간의 단위는 초다."""
import heapq

SECONDS = ((50,75,80,55,90,45), (420,470,330,100,55,45))


def schedule(rows, policy="deadline", stations=2):
    """도착한 작업만 대기열에 넣고, 빈 조리대가 생길 때마다 다음 주문을 확정한다."""
    if policy not in ("deadline", "fifo", "short") or stations not in (1,2):
        raise ValueError("조리 정책 확인")
    base = min((r[2] for r in rows), default=0)
    result = []
    for shop in (0,1):
        future, waiting = [], []
        workers = [(0, i) for i in range(stations)]
        for row in rows:
            if row[0] != shop:
                continue
            cost = sum(q*sec for q,sec in zip(row[4:], SECONDS[shop]))
            arrival = (row[2]-base)//1000
            due = arrival + (180 if cost <= 100 else 600)
            heapq.heappush(future, (arrival, row[1], cost, due))
        while future or waiting:
            free, worker = heapq.heappop(workers)
            start = free if waiting else max(free, future[0][0])
            while future and future[0][0] <= start:
                at, number, cost, due = heapq.heappop(future)
                priority = {"deadline": due, "short": cost, "fifo": at}[policy]
                heapq.heappush(waiting, (priority, at, number, cost, due))
            _, at, number, cost, due = heapq.heappop(waiting)
            end = start + cost
            result.append(dict(shop=shop, number=number, worker=worker+1, start=start,
                               wait=start-at, end=end, late=max(0,end-due)))
            heapq.heappush(workers, (end, worker))
    return sorted(result, key=lambda x:(x["start"],x["shop"],x["number"]))

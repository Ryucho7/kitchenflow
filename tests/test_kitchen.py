"""외부 계정 없이 KitchenFlow의 정상 동작과 실패 경계를 확인한다."""
import unittest
from src.kitchen import *


class Rules(unittest.TestCase):
    """업무 규칙이 우연한 실행 순서에 의존하지 않는지 검증한다."""
    def test_order(self):
        # 긴 작업 다음에 도착한 짧은 주문이 대기 중인 긴 작업보다 앞설 수 있다.
        rows = [[1,i,0,1,*menu] for i,menu in enumerate([[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,1,0]])]
        self.assertEqual([r["number"] for r in schedule(rows,"short",1)],[2,0,1])
        self.assertLess(schedule(rows,"fifo",2)[1]["wait"],schedule(rows,"fifo",1)[1]["wait"])
        rows[-1][2] = 1000000
        self.assertEqual(schedule(rows,"deadline",1)[-1]["start"],1000)

    def test_empty(self):
        self.assertEqual(schedule([]),[])
        with self.assertRaises(ValueError):
            schedule([],"fifo",0)

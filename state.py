from typing import TypedDict, Annotated
import operator


class AgentState(TypedDict):
    topic: str                                        # 使用者輸入的主題
    sub_questions: list[str]                          # planner 拆解出的子問題
    search_results: Annotated[list[str], operator.add] # researcher 累積的搜尋結果
    report: str                                       # writer 產出的最終報告
    iterations: int                                   # researcher 已執行次數

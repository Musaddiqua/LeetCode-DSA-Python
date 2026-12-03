
from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        group_graph = defaultdict(list)
        item_graph = defaultdict(list)

        group_indegree = [0] * m
        item_indegree = [0] * n

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1

                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort for groups
        def topo_sort(graph, indegree, size):
            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            return result

        # Sort groups
        sorted_groups = topo_sort(group_graph, group_indegree, m)

        if len(sorted_groups) != m:
            return []

        # Sort all items
        sorted_items = topo_sort(item_graph, item_indegree, n)

        if len(sorted_items) != n:
            return []

        # Collect items belonging to each group
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Build final answer in group order
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer

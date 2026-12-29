<div align="center">

# 🧠 LeetCode Auto-Solver

### Daily Python solutions — automated, deduplicated, and domain-focused

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![LeetCode](https://img.shields.io/badge/LeetCode-Automated-FFA116?style=for-the-badge&logo=leetcode&logoColor=black)](https://leetcode.com/)
[![GitHub Actions](https://img.shields.io/badge/Automated-Daily-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

**Two new problems every day. Zero duplicates. Strictly Python. Focused on the domains that matter.**

</div>

---

## 🎯 What This Repository Does

This repository is **automatically updated every day** by an AI agent that:

- 🐍 Solves **2 new LeetCode problems per day** in **Python**
- 📈 Follows a **strict difficulty order**: `Easy → Medium → Hard`
- 🚫 **Never solves the same problem twice** (tracked via `solved_problems.json`)
- 🎯 Only picks problems from **four target domains**:
  - 🔐 **Cybersecurity** — Security, Cryptography, Hash Function, Trie, Bloom Filter
  - 🤖 **Machine Learning / AI** — Math, Matrix, Probability, Random, Design
  - 📊 **Data Science** — Data Stream, Heap, Sliding Window, Two Pointers, SQL
  - 🎨 **UI/UX Design** — Design, System Design (e.g., LRU Cache, Browser History)
- ✅ Commits and pushes solutions directly to `main`

---

## 📊 Progress Dashboard

> These stats are read from `solved_problems.json` and refreshed after every automated run.

| Metric | Value |
|---|---|
| 🧩 **Total Solved** | `<!-- AUTO:total_solved -->` |
| 🟢 **Easy** | `<!-- AUTO:easy_count -->` |
| 🟡 **Medium** | `<!-- AUTO:medium_count -->` |
| 🔴 **Hard** | `<!-- AUTO:hard_count -->` |
| 🔐 **Cybersecurity** | `<!-- AUTO:cyber_count -->` |
| 🤖 **ML / AI** | `<!-- AUTO:ml_count -->` |
| 📊 **Data Science** | `<!-- AUTO:ds_count -->` |
| 🎨 **UI/UX Design** | `<!-- AUTO:uiux_count -->` |
| 📅 **Last Run** | `<!-- AUTO:last_run -->` |

---

## 🗂️ Repository Structure




Each solution file follows this format:

```python
# Problem: Two Sum
# Difficulty: Easy
# Domain: Data Science
# Link: https://leetcode.com/problems/two-sum/
# Time: O(n) | Space: O(n)

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            if target - n in seen:
                return [seen[target - n], i]
            seen[n] = i


            


# Apex
/automation every day at 8:00 AM local time, solve exactly 2 new LeetCode problems using Python and commit the solutions to my GitHub repository.

Repository: <YOUR_GITHUB_REPO_URL>
Branch: main
Language: Python (strictly — every solution must be written in Python)

DOMAIN FILTERING (CRITICAL — READ FIRST):
Only select problems that belong to one of these target domains:
1. Cybersecurity — problems tagged with security-related topics such as "Security", "Cryptography", "Hash Function", "SQL", "Trie", or "Bloom Filter".
2. Machine Learning / AI — problems tagged with "Machine Learning", "Math", "Matrix", "Random", "Probability", "Design", or "Data Stream".
3. Data Science — problems tagged with "Data Stream", "Heap (Priority Queue)", "Sliding Window", "Two Pointers", "SQL", or "Database".
4. UI/UX Design — problems tagged with "Design" or "System Design" (e.g., Design Browser History, LRU Cache).

Use the LeetCode GraphQL API at `https://leetcode.com/graphql` with the `problemsetQuestionList` query and the `topicTags` filter. Only consider problems whose `topicTags` array contains at least one of the tags listed above. Do not solve problems outside these domains.

DEDUPLICATION & PROGRESS CHECK (CRITICAL):
Before selecting any problem, fetch `solved_problems.json` from the `main` branch of the GitHub repository (read it directly from GitHub, not just local disk).
- The file is a JSON object:
  {
    "solved_ids": [1, 2, ...],
    "last_difficulty": "Easy" | "Medium" | "Hard",
    "counts": { "Easy": N, "Medium": N, "Hard": N },
    "domains_solved": { "Cybersecurity": N, "ML_AI": N, "DataScience": N, "UI_UX": N }
  }
- If the file does not exist on GitHub, create it with `solved_ids: []`, `last_difficulty: null`, and all counts at 0.
- Only select problems whose numeric ID is NOT in `solved_ids`.
- After solving, append the new problem IDs to `solved_ids`, update `counts`, set `last_difficulty` to the highest difficulty solved in this run, and update `domains_solved` accordingly.

DIFFICULTY ORDERING (STRICT):
Pick problems in this order: Easy first, then Medium, then Hard.
- Always exhaust Easy problems within the target domains before moving to Medium.
- Always exhaust Medium problems within the target domains before moving to Hard.
- If `last_difficulty` is "Easy", do not pick a Medium or Hard problem unless no Easy problems remain in the target domains.
- If `last_difficulty` is "Medium", do not pick a Hard problem unless no Medium problems remain in the target domains.
- Within the same difficulty, pick problems in ascending order of numeric ID.

SELECTION LOGIC:
1. Query the GraphQL API for problems filtered by difficulty and `topicTags` matching your target domains.
2. Exclude premium-only problems (`paidOnly: true`) and any problem whose ID is in `solved_ids`.
3. Pick the first 2 matching problems according to the difficulty ordering above.
4. If fewer than 2 matching problems exist at the current difficulty, exhaust them and then move to the next difficulty in the order Easy → Medium → Hard.
5. If no problems remain across all difficulties, report that the domain-filtered pool is exhausted and stop.

SOLVING RULE:
For each selected problem:
1. Fetch the full problem statement from LeetCode.
2. Write a correct, efficient Python solution.
3. Save it as `leetcode/<problem_id>_<slug>.py` (e.g., `leetcode/1_two_sum.py`).
4. Include a comment at the top with the problem title, difficulty, domain tag, and a link to the problem.
5. Add a brief comment explaining time and space complexity.

COMMIT RULE:
Stage the two new solution files and the updated `solved_problems.json`.
Commit with the message: `Daily LeetCode: 2 new problems (<date>, <difficulty mix>, <domains>)`.
Push to `main` on GitHub.
After pushing, verify the commit exists by checking `solved_problems.json` on the remote branch. If the push failed or the file is not updated, retry once and report the failure.

IMPORTANT:
- Every solution MUST be in Python.
- Never solve a problem outside the target domains.
- Never solve a problem already in `solved_ids`.
- The difficulty ordering rule is non-negotiable: Easy → Medium → Hard within the filtered domain pool.

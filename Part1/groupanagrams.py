# Q5. Algorithm: Group Anagrams

# Given an array of strings strs, group the anagrams together. You can return the answer in any
# order.
# An anagram is a word or phrase formed by rearranging the letters of a different word or phrase,
# typically using all the original letters exactly once.
# Example:
# Input: strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
# Output: [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]] (Order of inner lists and elements within
# them may vary)

## function definition 

def group_anagram(strs):
    group = {}

    for word in strs:
        key = "".join(sorted(word))

        if key not in group:
            group[key] = []

        group[key].append(word)

    return list(group.values())


## driver code

print(group_anagram(["eat", "tea", "tan", "ate", "nat", "bat"]))

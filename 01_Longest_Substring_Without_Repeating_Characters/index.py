def longest_substring(s: str) -> str:
    unique_string = set()

    for right in range(len(s)):
        if s[right] in unique_string:
            continue
        else:
            unique_string.add(s[right])
    
    return ''.join(unique_string)
    
print(longest_substring('abcdabcsd'))

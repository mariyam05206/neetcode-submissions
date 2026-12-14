class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded = encoded + str(len(s)) + "#" + s
        return encoded

       
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0

        while i < len(s):
            separator = s.find("#", i)
            length = int(s[i:separator])
            start = separator + 1
            end = start + length 
            word = s [start:end] 
            decoded.append(word)
            i = end 
        return decoded 

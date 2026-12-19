class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr = ""
        for s in strs:
            prefix = "#" + str(len(s)) + "#"
            encodedStr += (prefix + s)

        return encodedStr

    def decode(self, s: str) -> List[str]:
        decodedStrs = []
        i = 0
        while i < len(s):
            i += 1 # skip #
            strLenStr = ""
            while s[i] != '#':
                strLenStr += s[i]
                i += 1
            i += 1 # skip #
            strLen = int(strLenStr)

            decodedStr = ""
            for j in range(strLen):
                decodedStr += s[i]
                i += 1
            decodedStrs.append(decodedStr)

        return decodedStrs


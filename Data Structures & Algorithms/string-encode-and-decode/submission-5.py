class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == [""]:
            return ' '
        if strs == []:
            return ''
        out = ""
        for x in strs:
            out += x
            out += "|||"
        return out[:-3]

    def decode(self, s: str) -> List[str]:
        if s == ' ':
            return [""]
        if s == '':
            return []
        return s.split("|||")
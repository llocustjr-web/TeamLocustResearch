# Luke Letter-by-Letter Command Mapping — Full ASCII Table

Built from the table in your screenshot: characters paired with their standard decimal ASCII values (the visible rows check out: `~`=126, `;`=59, `:`=58, `'`=39, `,`=44, `.`=46, `/`=47, `?`=63), plus the screenshot's own rule that a character is encoded by replacing it with its ASCII value (its example: `a` = 97).

## The Luke layer

- **Standard value** = the ordinary ASCII / Unicode code point: decimal, hex (`U+00XX`), and 8-bit binary.
- **Luke value** = the standard value, with one substitution: **L = 0**, the anchor. The sign does not matter: **-L = 0** as a coordinate value.
- **Reasoning behind the anchor, in Luke's notation:** `|b0&b1|` is the reasoning behind L = 0.
- I applied the anchor to both `L` and `l` in the Luke column, because command names are normally lowercase (`kill` in Debian / PowerShell). The standard column keeps the true values (`L`=76, `l`=108) side by side, so the substitution is explicit and can be made case-sensitive later if you want.
- **Lossy by design:** in Luke encoding, `0` at an L/l position means "anchor", but standard `0` is also NUL. So a Luke-encoded sequence cannot be decoded back uniquely unless the original positions of L/l are known or marked. Keep the character positions when decoding matters.
- Encoding the *string* `-L` character by character gives `(45, 0)` — hyphen, then anchor. Evaluating `-L` as a *coordinate* in your formalization gives `0`. Both statements are kept separate in this mapping.

## Worked examples

| Text | Standard sequence | Luke sequence |
|---|---|---|
| `KILL` | 75, 73, 76, 76 | 75, 73, 0, 0 |
| `kill` | 107, 105, 108, 108 | 107, 105, 0, 0 |
| `LUKE` | 76, 85, 75, 69 | 0, 85, 75, 69 |
| `LOCUST` | 76, 79, 67, 85, 83, 84 | 0, 79, 67, 85, 83, 84 |
| `-L (as a string)` | 45, 76 | 45, 0 |

## Full mapping (ASCII 0–127)

| Dec | Hex | Binary | Char | Name | Luke Dec | Luke Hex | Luke Binary | Note |
|---:|---|---|---|---|---:|---|---|---|
| 0 | U+0000 | 00000000 | `NUL` | Null | 0 | U+0000 | 00000000 | Standard NUL; note Luke anchor also uses 0, so Luke encoding is lossy at L/l positions |
| 1 | U+0001 | 00000001 | `SOH` | Start of Heading | 1 | U+0001 | 00000001 |  |
| 2 | U+0002 | 00000010 | `STX` | Start of Text | 2 | U+0002 | 00000010 |  |
| 3 | U+0003 | 00000011 | `ETX` | End of Text | 3 | U+0003 | 00000011 |  |
| 4 | U+0004 | 00000100 | `EOT` | End of Transmission | 4 | U+0004 | 00000100 |  |
| 5 | U+0005 | 00000101 | `ENQ` | Enquiry | 5 | U+0005 | 00000101 |  |
| 6 | U+0006 | 00000110 | `ACK` | Acknowledge | 6 | U+0006 | 00000110 |  |
| 7 | U+0007 | 00000111 | `BEL` | Bell | 7 | U+0007 | 00000111 |  |
| 8 | U+0008 | 00001000 | `BS` | Backspace | 8 | U+0008 | 00001000 |  |
| 9 | U+0009 | 00001001 | `HT` | Horizontal Tab | 9 | U+0009 | 00001001 |  |
| 10 | U+000A | 00001010 | `LF` | Line Feed | 10 | U+000A | 00001010 |  |
| 11 | U+000B | 00001011 | `VT` | Vertical Tab | 11 | U+000B | 00001011 |  |
| 12 | U+000C | 00001100 | `FF` | Form Feed | 12 | U+000C | 00001100 |  |
| 13 | U+000D | 00001101 | `CR` | Carriage Return | 13 | U+000D | 00001101 |  |
| 14 | U+000E | 00001110 | `SO` | Shift Out | 14 | U+000E | 00001110 |  |
| 15 | U+000F | 00001111 | `SI` | Shift In | 15 | U+000F | 00001111 |  |
| 16 | U+0010 | 00010000 | `DLE` | Data Link Escape | 16 | U+0010 | 00010000 |  |
| 17 | U+0011 | 00010001 | `DC1` | Device Control 1 | 17 | U+0011 | 00010001 |  |
| 18 | U+0012 | 00010010 | `DC2` | Device Control 2 | 18 | U+0012 | 00010010 |  |
| 19 | U+0013 | 00010011 | `DC3` | Device Control 3 | 19 | U+0013 | 00010011 |  |
| 20 | U+0014 | 00010100 | `DC4` | Device Control 4 | 20 | U+0014 | 00010100 |  |
| 21 | U+0015 | 00010101 | `NAK` | Negative Acknowledge | 21 | U+0015 | 00010101 |  |
| 22 | U+0016 | 00010110 | `SYN` | Synchronous Idle | 22 | U+0016 | 00010110 |  |
| 23 | U+0017 | 00010111 | `ETB` | End of Transmission Block | 23 | U+0017 | 00010111 |  |
| 24 | U+0018 | 00011000 | `CAN` | Cancel | 24 | U+0018 | 00011000 |  |
| 25 | U+0019 | 00011001 | `EM` | End of Medium | 25 | U+0019 | 00011001 |  |
| 26 | U+001A | 00011010 | `SUB` | Substitute | 26 | U+001A | 00011010 |  |
| 27 | U+001B | 00011011 | `ESC` | Escape | 27 | U+001B | 00011011 |  |
| 28 | U+001C | 00011100 | `FS` | File Separator | 28 | U+001C | 00011100 |  |
| 29 | U+001D | 00011101 | `GS` | Group Separator | 29 | U+001D | 00011101 |  |
| 30 | U+001E | 00011110 | `RS` | Record Separator | 30 | U+001E | 00011110 |  |
| 31 | U+001F | 00011111 | `US` | Unit Separator | 31 | U+001F | 00011111 |  |
| 32 | U+0020 | 00100000 | `␣` | Space | 32 | U+0020 | 00100000 |  |
| 33 | U+0021 | 00100001 | `!` | EXCLAMATION MARK | 33 | U+0021 | 00100001 |  |
| 34 | U+0022 | 00100010 | `"` | QUOTATION MARK | 34 | U+0022 | 00100010 |  |
| 35 | U+0023 | 00100011 | `#` | NUMBER SIGN | 35 | U+0023 | 00100011 |  |
| 36 | U+0024 | 00100100 | `$` | DOLLAR SIGN | 36 | U+0024 | 00100100 |  |
| 37 | U+0025 | 00100101 | `%` | PERCENT SIGN | 37 | U+0025 | 00100101 |  |
| 38 | U+0026 | 00100110 | `&` | AMPERSAND | 38 | U+0026 | 00100110 |  |
| 39 | U+0027 | 00100111 | `'` | APOSTROPHE | 39 | U+0027 | 00100111 |  |
| 40 | U+0028 | 00101000 | `(` | LEFT PARENTHESIS | 40 | U+0028 | 00101000 |  |
| 41 | U+0029 | 00101001 | `)` | RIGHT PARENTHESIS | 41 | U+0029 | 00101001 |  |
| 42 | U+002A | 00101010 | `*` | ASTERISK | 42 | U+002A | 00101010 |  |
| 43 | U+002B | 00101011 | `+` | PLUS SIGN | 43 | U+002B | 00101011 |  |
| 44 | U+002C | 00101100 | `,` | COMMA | 44 | U+002C | 00101100 |  |
| 45 | U+002D | 00101101 | `-` | HYPHEN-MINUS | 45 | U+002D | 00101101 |  |
| 46 | U+002E | 00101110 | `.` | FULL STOP | 46 | U+002E | 00101110 |  |
| 47 | U+002F | 00101111 | `/` | SOLIDUS | 47 | U+002F | 00101111 |  |
| 48 | U+0030 | 00110000 | `0` | DIGIT ZERO | 48 | U+0030 | 00110000 |  |
| 49 | U+0031 | 00110001 | `1` | DIGIT ONE | 49 | U+0031 | 00110001 |  |
| 50 | U+0032 | 00110010 | `2` | DIGIT TWO | 50 | U+0032 | 00110010 |  |
| 51 | U+0033 | 00110011 | `3` | DIGIT THREE | 51 | U+0033 | 00110011 |  |
| 52 | U+0034 | 00110100 | `4` | DIGIT FOUR | 52 | U+0034 | 00110100 |  |
| 53 | U+0035 | 00110101 | `5` | DIGIT FIVE | 53 | U+0035 | 00110101 |  |
| 54 | U+0036 | 00110110 | `6` | DIGIT SIX | 54 | U+0036 | 00110110 |  |
| 55 | U+0037 | 00110111 | `7` | DIGIT SEVEN | 55 | U+0037 | 00110111 |  |
| 56 | U+0038 | 00111000 | `8` | DIGIT EIGHT | 56 | U+0038 | 00111000 |  |
| 57 | U+0039 | 00111001 | `9` | DIGIT NINE | 57 | U+0039 | 00111001 |  |
| 58 | U+003A | 00111010 | `:` | COLON | 58 | U+003A | 00111010 |  |
| 59 | U+003B | 00111011 | `;` | SEMICOLON | 59 | U+003B | 00111011 |  |
| 60 | U+003C | 00111100 | `<` | LESS-THAN SIGN | 60 | U+003C | 00111100 |  |
| 61 | U+003D | 00111101 | `=` | EQUALS SIGN | 61 | U+003D | 00111101 |  |
| 62 | U+003E | 00111110 | `>` | GREATER-THAN SIGN | 62 | U+003E | 00111110 |  |
| 63 | U+003F | 00111111 | `?` | QUESTION MARK | 63 | U+003F | 00111111 |  |
| 64 | U+0040 | 01000000 | `@` | COMMERCIAL AT | 64 | U+0040 | 01000000 |  |
| 65 | U+0041 | 01000001 | `A` | LATIN CAPITAL LETTER A | 65 | U+0041 | 01000001 |  |
| 66 | U+0042 | 01000010 | `B` | LATIN CAPITAL LETTER B | 66 | U+0042 | 01000010 |  |
| 67 | U+0043 | 01000011 | `C` | LATIN CAPITAL LETTER C | 67 | U+0043 | 01000011 |  |
| 68 | U+0044 | 01000100 | `D` | LATIN CAPITAL LETTER D | 68 | U+0044 | 01000100 |  |
| 69 | U+0045 | 01000101 | `E` | LATIN CAPITAL LETTER E | 69 | U+0045 | 01000101 |  |
| 70 | U+0046 | 01000110 | `F` | LATIN CAPITAL LETTER F | 70 | U+0046 | 01000110 |  |
| 71 | U+0047 | 01000111 | `G` | LATIN CAPITAL LETTER G | 71 | U+0047 | 01000111 |  |
| 72 | U+0048 | 01001000 | `H` | LATIN CAPITAL LETTER H | 72 | U+0048 | 01001000 |  |
| 73 | U+0049 | 01001001 | `I` | LATIN CAPITAL LETTER I | 73 | U+0049 | 01001001 |  |
| 74 | U+004A | 01001010 | `J` | LATIN CAPITAL LETTER J | 74 | U+004A | 01001010 |  |
| 75 | U+004B | 01001011 | `K` | LATIN CAPITAL LETTER K | 75 | U+004B | 01001011 |  |
| 76 | U+004C | 01001100 | `L` | LATIN CAPITAL LETTER L | 0 | ANCHOR 0 | 00000000 | Anchor: standard 76 replaced by 0 under Luke rule |
| 77 | U+004D | 01001101 | `M` | LATIN CAPITAL LETTER M | 77 | U+004D | 01001101 |  |
| 78 | U+004E | 01001110 | `N` | LATIN CAPITAL LETTER N | 78 | U+004E | 01001110 |  |
| 79 | U+004F | 01001111 | `O` | LATIN CAPITAL LETTER O | 79 | U+004F | 01001111 |  |
| 80 | U+0050 | 01010000 | `P` | LATIN CAPITAL LETTER P | 80 | U+0050 | 01010000 |  |
| 81 | U+0051 | 01010001 | `Q` | LATIN CAPITAL LETTER Q | 81 | U+0051 | 01010001 |  |
| 82 | U+0052 | 01010010 | `R` | LATIN CAPITAL LETTER R | 82 | U+0052 | 01010010 |  |
| 83 | U+0053 | 01010011 | `S` | LATIN CAPITAL LETTER S | 83 | U+0053 | 01010011 |  |
| 84 | U+0054 | 01010100 | `T` | LATIN CAPITAL LETTER T | 84 | U+0054 | 01010100 |  |
| 85 | U+0055 | 01010101 | `U` | LATIN CAPITAL LETTER U | 85 | U+0055 | 01010101 |  |
| 86 | U+0056 | 01010110 | `V` | LATIN CAPITAL LETTER V | 86 | U+0056 | 01010110 |  |
| 87 | U+0057 | 01010111 | `W` | LATIN CAPITAL LETTER W | 87 | U+0057 | 01010111 |  |
| 88 | U+0058 | 01011000 | `X` | LATIN CAPITAL LETTER X | 88 | U+0058 | 01011000 |  |
| 89 | U+0059 | 01011001 | `Y` | LATIN CAPITAL LETTER Y | 89 | U+0059 | 01011001 |  |
| 90 | U+005A | 01011010 | `Z` | LATIN CAPITAL LETTER Z | 90 | U+005A | 01011010 |  |
| 91 | U+005B | 01011011 | `[` | LEFT SQUARE BRACKET | 91 | U+005B | 01011011 |  |
| 92 | U+005C | 01011100 | `\` | REVERSE SOLIDUS | 92 | U+005C | 01011100 |  |
| 93 | U+005D | 01011101 | `]` | RIGHT SQUARE BRACKET | 93 | U+005D | 01011101 |  |
| 94 | U+005E | 01011110 | `^` | CIRCUMFLEX ACCENT | 94 | U+005E | 01011110 |  |
| 95 | U+005F | 01011111 | `_` | LOW LINE | 95 | U+005F | 01011111 |  |
| 96 | U+0060 | 01100000 | `\`` | GRAVE ACCENT | 96 | U+0060 | 01100000 |  |
| 97 | U+0061 | 01100001 | `a` | LATIN SMALL LETTER A | 97 | U+0061 | 01100001 |  |
| 98 | U+0062 | 01100010 | `b` | LATIN SMALL LETTER B | 98 | U+0062 | 01100010 |  |
| 99 | U+0063 | 01100011 | `c` | LATIN SMALL LETTER C | 99 | U+0063 | 01100011 |  |
| 100 | U+0064 | 01100100 | `d` | LATIN SMALL LETTER D | 100 | U+0064 | 01100100 |  |
| 101 | U+0065 | 01100101 | `e` | LATIN SMALL LETTER E | 101 | U+0065 | 01100101 |  |
| 102 | U+0066 | 01100110 | `f` | LATIN SMALL LETTER F | 102 | U+0066 | 01100110 |  |
| 103 | U+0067 | 01100111 | `g` | LATIN SMALL LETTER G | 103 | U+0067 | 01100111 |  |
| 104 | U+0068 | 01101000 | `h` | LATIN SMALL LETTER H | 104 | U+0068 | 01101000 |  |
| 105 | U+0069 | 01101001 | `i` | LATIN SMALL LETTER I | 105 | U+0069 | 01101001 |  |
| 106 | U+006A | 01101010 | `j` | LATIN SMALL LETTER J | 106 | U+006A | 01101010 |  |
| 107 | U+006B | 01101011 | `k` | LATIN SMALL LETTER K | 107 | U+006B | 01101011 |  |
| 108 | U+006C | 01101100 | `l` | LATIN SMALL LETTER L | 0 | ANCHOR 0 | 00000000 | Anchor applied case-insensitively for command names: standard 108 replaced by 0 (see note in document) |
| 109 | U+006D | 01101101 | `m` | LATIN SMALL LETTER M | 109 | U+006D | 01101101 |  |
| 110 | U+006E | 01101110 | `n` | LATIN SMALL LETTER N | 110 | U+006E | 01101110 |  |
| 111 | U+006F | 01101111 | `o` | LATIN SMALL LETTER O | 111 | U+006F | 01101111 |  |
| 112 | U+0070 | 01110000 | `p` | LATIN SMALL LETTER P | 112 | U+0070 | 01110000 |  |
| 113 | U+0071 | 01110001 | `q` | LATIN SMALL LETTER Q | 113 | U+0071 | 01110001 |  |
| 114 | U+0072 | 01110010 | `r` | LATIN SMALL LETTER R | 114 | U+0072 | 01110010 |  |
| 115 | U+0073 | 01110011 | `s` | LATIN SMALL LETTER S | 115 | U+0073 | 01110011 |  |
| 116 | U+0074 | 01110100 | `t` | LATIN SMALL LETTER T | 116 | U+0074 | 01110100 |  |
| 117 | U+0075 | 01110101 | `u` | LATIN SMALL LETTER U | 117 | U+0075 | 01110101 |  |
| 118 | U+0076 | 01110110 | `v` | LATIN SMALL LETTER V | 118 | U+0076 | 01110110 |  |
| 119 | U+0077 | 01110111 | `w` | LATIN SMALL LETTER W | 119 | U+0077 | 01110111 |  |
| 120 | U+0078 | 01111000 | `x` | LATIN SMALL LETTER X | 120 | U+0078 | 01111000 |  |
| 121 | U+0079 | 01111001 | `y` | LATIN SMALL LETTER Y | 121 | U+0079 | 01111001 |  |
| 122 | U+007A | 01111010 | `z` | LATIN SMALL LETTER Z | 122 | U+007A | 01111010 |  |
| 123 | U+007B | 01111011 | `{` | LEFT CURLY BRACKET | 123 | U+007B | 01111011 |  |
| 124 | U+007C | 01111100 | `\|` | VERTICAL LINE | 124 | U+007C | 01111100 |  |
| 125 | U+007D | 01111101 | `}` | RIGHT CURLY BRACKET | 125 | U+007D | 01111101 |  |
| 126 | U+007E | 01111110 | `~` | TILDE | 126 | U+007E | 01111110 |  |
| 127 | U+007F | 01111111 | `DEL` | Delete | 127 | U+007F | 01111111 |  |

## Rule, stated formally

```text
E_Luke(c) = 0            if c in {L, l}   (anchor; -L evaluates to 0 as a coordinate)
E_Luke(c) = ord(c)       otherwise
E_Luke(KILL) = (75, 73, 0, 0)
E_Luke(kill) = (107, 105, 0, 0)
```

## Ket notation and the prime — lithium-ion current

Added at Luke's request, **without the L = 0 anchor**: in this section the letters carry their standard values.

```text
|l> = |108>        |i> = |105>        |L> = |76>        |I> = |73>
|li>  = |l> ⊗ |i> = |108, 105>

|li'> = Û_Li(Q) |li>     the prime = the state after lithium-ion current has passed
Q = I · t                charge passed (current × time)
N = Q / e                number of Li+ ions transported, each carrying one e
```

The prime is defined by the lithium-ion current alone; the anchor rule is not applied in this section.

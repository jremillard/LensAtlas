# Zoom copying lens, 135.4 mm F/8, magnification 0.64 to 2

- lens: US4707082A/example-1
- source: US4707082A
- example: Example 1, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine that makes copies between 0.64 and 2 times the size of the original, by
Asahi Kogaku (Pentax). The middle group is fully symmetrical, so only three different lenses have to
be made for it. A single negative lens on each side moves in and out. The original and the copy stay
where they are. From the patent "Variable magnification copying lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number 8 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d2 | d12 | d14 |
|---|---|---|---|---|---|
| 1 | -0.64 | 314.21 | 6.301 | 6.297 | 195.3 |
| 2 | -1 | 257.536 | 3.333 | 3 | 258.134 |
| 3 | -2 | 160.916 | 10.6 | 11.074 | 339.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.416 | 3 | 1.62299 / 58.2 |  |
| 2 | -138.849 | d2 | air |  |
| 3 | 22.71 | 3.861 | 1.62299 / 58.2 |  |
| 4 | 34.29 | 0.727 | air |  |
| 5 | 71.747 | 1.2 | 1.60342 / 38.0 |  |
| 6 | 22.266 | 3.009 | air |  |
| 7 | 41.545 | 3.991 | 1.67003 / 47.3 |  |
| 8 | -41.545 | 3.009 | air |  |
| 9 | -22.266 | 1.2 | 1.60342 / 38.0 |  |
| 10 | -71.747 | 0.727 | air |  |
| 11 | -34.29 | 3.861 | 1.62299 / 58.2 |  |
| 12 | -22.71 | d12 | air |  |
| 13 | 138.849 | 3 | 1.62299 / 58.2 |  |
| 14 | 64.416 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 135.4 | mm | 0.4 | printed | head of the table |
| bf_1 | distance of the picture behind the last surface | position 1 | 195.3 | mm | 0.78 | printed | head of the table, f_B |
| bf_2 | distance of the picture behind the last surface | position 2 | 258.134 | mm | 1.03 | printed | table, last row |
| bf_3 | distance of the picture behind the last surface | position 3 | 339.5 | mm | 1.36 | printed | head of the table, f_B |
| total | distance from original to copy | every position | 550.9 | mm | 1.4 | printed | head of the table, L |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the two variable spaces at a magnification of -1 and, behind it, at -0.64 and -2.
  The object distances are calculated from the magnification.
- F/8 is for a distant object. At unity magnification the effective F-number is 16, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

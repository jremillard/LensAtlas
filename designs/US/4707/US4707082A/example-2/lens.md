# Zoom copying lens, 135.4 mm F/8, magnification 0.64 to 2

- lens: US4707082A/example-2
- source: US4707082A
- example: Example 2, in text.md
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
| 1 | -0.64 | 314.743 | 5.887 | 6.208 | 195.2 |
| 2 | -1 | 258 | 3 | 3 | 257.96 |
| 3 | -2 | 161.514 | 10.069 | 10.853 | 339.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.331 | 3 | 1.62041 / 60.3 |  |
| 2 | -142.2 | d2 | air |  |
| 3 | 22.798 | 3.973 | 1.62041 / 60.3 |  |
| 4 | 34.206 | 0.709 | air |  |
| 5 | 69.778 | 1.2 | 1.60342 / 38.0 |  |
| 6 | 22.297 | 3.01 | air |  |
| 7 | 41.497 | 3.988 | 1.67003 / 47.3 |  |
| 8 | -41.497 | 3.01 | air |  |
| 9 | -22.297 | 1.2 | 1.60342 / 38.0 |  |
| 10 | -69.778 | 0.709 | air |  |
| 11 | -34.206 | 3.973 | 1.62041 / 60.3 |  |
| 12 | -22.798 | d12 | air |  |
| 13 | 142.2 | 3 | 1.62041 / 60.3 |  |
| 14 | 64.331 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 135.4 | mm | 0.4 | printed | head of the table |
| bf_1 | distance of the picture behind the last surface | position 1 | 195.2 | mm | 0.78 | printed | head of the table, f_B |
| bf_2 | distance of the picture behind the last surface | position 2 | 257.96 | mm | 1.03 | printed | table, last row |
| bf_3 | distance of the picture behind the last surface | position 3 | 339.6 | mm | 1.36 | printed | head of the table, f_B |
| total | distance from original to copy | every position | 551 | mm | 1.4 | printed | head of the table, L |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the two variable spaces at a magnification of -1 and, behind it, at -0.64 and -2.
  The object distances are calculated from the magnification.
- F/8 is for a distant object. At unity magnification the effective F-number is 16, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

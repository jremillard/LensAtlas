# Zoom copying lens, 136 mm F/8, magnification 0.64 to 2

- lens: US4707082A/example-4
- source: US4707082A
- example: Example 4, in text.md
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
| 1 | -0.64 | 309.435 | 9.442 | 10.157 | 189 |
| 2 | -1 | 255.998 | 3 | 3 | 255.904 |
| 3 | -2 | 150.731 | 18.894 | 20.659 | 327.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.366 | 3 | 1.70154 / 41.2 |  |
| 2 | -138.841 | d2 | air |  |
| 3 | 31.604 | 4.441 | 1.69680 / 55.5 |  |
| 4 | 63.302 | 2.151 | air |  |
| 5 | 257.538 | 1.334 | 1.59551 / 39.2 |  |
| 6 | 30.099 | 4.402 | air |  |
| 7 | 64.386 | 3.024 | 1.74400 / 44.7 |  |
| 8 | -64.386 | 4.402 | air |  |
| 9 | -30.099 | 1.334 | 1.59551 / 39.2 |  |
| 10 | -257.538 | 2.151 | air |  |
| 11 | -63.302 | 4.441 | 1.69680 / 55.5 |  |
| 12 | -31.604 | d12 | air |  |
| 13 | 138.841 | 3 | 1.70154 / 41.2 |  |
| 14 | 87.366 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 136 | mm | 0.4 | printed | head of the table |
| bf_1 | distance of the picture behind the last surface | position 1 | 189 | mm | 0.76 | printed | head of the table, f_B |
| bf_2 | distance of the picture behind the last surface | position 2 | 255.904 | mm | 1.02 | printed | table, last row |
| bf_3 | distance of the picture behind the last surface | position 3 | 327.7 | mm | 1.31 | printed | head of the table, f_B |
| total | distance from original to copy | every position | 552.8 | mm | 1.4 | printed | head of the table, L |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the two variable spaces at a magnification of -1 and, behind it, at -0.64 and -2.
  The object distances are calculated from the magnification.
- F/8 is for a distant object. At unity magnification the effective F-number is 16, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

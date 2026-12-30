# Zoom copying lens, 135.3 mm F/8, magnification 0.64 to 2

- lens: US4707082A/example-3
- source: US4707082A
- example: Example 3, in text.md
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
| 1 | -0.64 | 311.675 | 6.861 | 7.623 | 191.5 |
| 2 | -1 | 255.991 | 3 | 3.333 | 255.226 |
| 3 | -2 | 157.259 | 12.469 | 13.853 | 334 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70.16 | 3 | 1.51633 / 64.1 |  |
| 2 | -168.593 | d2 | air |  |
| 3 | 26.79 | 4.42 | 1.57135 / 53.0 |  |
| 4 | 43.621 | 2.24 | air |  |
| 5 | 113 | 1.2 | 1.60342 / 38.0 |  |
| 6 | 26.47 | 2.98 | air |  |
| 7 | 45.985 | 3.52 | 1.72000 / 50.2 |  |
| 8 | -45.985 | 2.98 | air |  |
| 9 | -26.47 | 1.2 | 1.60342 / 38.0 |  |
| 10 | -113 | 2.24 | air |  |
| 11 | -43.621 | 4.42 | 1.57135 / 53.0 |  |
| 12 | -26.79 | d12 | air |  |
| 13 | 168.593 | 3 | 1.51633 / 64.1 |  |
| 14 | 70.16 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 135.3 | mm | 0.4 | printed | head of the table |
| bf_1 | distance of the picture behind the last surface | position 1 | 191.5 | mm | 0.77 | printed | head of the table, f_B |
| bf_2 | distance of the picture behind the last surface | position 2 | 255.226 | mm | 1.02 | printed | table, last row |
| bf_3 | distance of the picture behind the last surface | position 3 | 334 | mm | 1.34 | printed | head of the table, f_B |
| total | distance from original to copy | every position | 548.6 | mm | 1.4 | printed | head of the table, L |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the two variable spaces at a magnification of -1 and, behind it, at -0.64 and -2.
  The object distances are calculated from the magnification.
- F/8 is for a distant object. At unity magnification the effective F-number is 16, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

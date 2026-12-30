# Cinema projection lens 105 mm, F/2.0, 5 elements

- lens: US4695136A/f-105mm
- source: US4695136A
- example: TABLE 1 with TABLE 3
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.0
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for 35 mm motion picture film. It belongs to a set in which the first three lenses
are always the same. This one has two rear lenses instead of one, for a shorter focal length. By
Schneider Kreuznach.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number 2.0 (relative opening 1:2.0 in the text).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43 | 14.38 | 1.6127 / 58.63 |  |
| 2 | -3764 | 0.1 | air |  |
| 3 | 38.56 | 5.8 | 1.6230 / 58.06 |  |
| 4 | 74.18 | 3.86 | air |  |
| 5 | -1118 | 2.12 | 1.6889 / 31.18 |  |
| 6 | 27.35 | 58.62 | air |  |
| 7 | 46.56 | 4 | 1.7550 / 52.23 |  |
| 8 | -128.02 | 0.4 | air |  |
| 9 | -111.25 | 8.5 | 1.5481 / 45.75 |  |
| 10 | 85 | 28.05 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | TABLE 3 |
| bf | distance from the last lens to the image |  | 28.05 | mm | 0.6 | printed | TABLE 3 |
| length | length of the lens, first to last vertex |  | 98.09 | mm | 0.4 | printed | TABLE 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed length is 0.31 mm longer than the sum of the printed thicknesses, and the printed
  distance to the image is 0.50 mm shorter than the calculated one. No single changed number
  explains both, so the table is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 19 elements, 16 to 192 mm

- lens: US4113356A/embodiment-1
- source: US4113356A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 192
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system with high zooming ratio".
It has 19 elements with spherical surfaces only. The focal length is 16 to 192 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | not given | not given | 1.63 | 71.05 | 1.37 | 25.4069 |
| 2 | 55.43 | not given | not given | 45.3 | 16.32 | 12.43 | 25.38564 |
| 3 | 192 | not given | not given | 66.72 | 5.96 | 1.37 | 25.38596 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.296 | 11.5 | 1.623 / 58.1 |  |
| 2 | 2197.098 | 0.2 | air |  |
| 3 | 213.115 | 3 | 1.805 / 25.4 |  |
| 4 | 85.546 | 3.5 | air |  |
| 5 | 89.756 | 17 | 1.623 / 58.1 |  |
| 6 | 758.509 | 0.2 | air |  |
| 7 | 99.704 | 9 | 1.623 / 58.1 |  |
| 8 | 316.846 | d8 | air |  |
| 9 | 429.751 | 6 | 1.805 / 25.4 |  |
| 10 | -78.647 | 1.8 | 1.697 / 55.5 |  |
| 11 | 37.297 | 4.8 | air |  |
| 12 | -223.383 | 3.8 | 1.805 / 25.4 |  |
| 13 | -62.115 | 1.2 | 1.697 / 55.5 |  |
| 14 | 65.013 | 4.6 | air |  |
| 15 | -36.284 | 1.6 | 1.62 / 60.3 |  |
| 16 | -469.412 | d16 | air |  |
| 17 | -41.846 | 0.8 | 1.56 / 61.1 |  |
| 18 | 40.239 | 2.4 | 1.548 / 45.8 |  |
| 19 | -753.479 | d19 | air |  |
| 20 | 196.376 | 2.8 | 1.516 / 64.2 |  |
| 21 | -64.862 | 0.2 | air |  |
| 22 | 77.367 | 2.5 | 1.516 / 64.2 |  |
| 23 | -171.623 | 0.6 | air |  |
| 24 | 1114.209 | 2.5 | 1.516 / 64.2 |  |
| 25 | -118.819 | 0.2 | air |  |
| 26 | 29.349 | 18 | 1.515 / 54.7 |  |
| 27 | -28.1 | 1.8 | 1.755 / 27.5 |  |
| 28 | 1438.933 | 10.8 | air |  |
| 29 | 72.293 | 1.8 | 1.755 / 27.5 |  |
| 30 | 18.709 | 9.5 | air |  |
| 31 | 63.955 | 3 | 1.541 / 47.2 |  |
| 32 | -200.489 | 0.2 | air |  |
| 33 | 32.745 | 4 | 1.541 / 47.2 |  |
| 34 | -59.973 | d34 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | embodiment 1 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | embodiment 1 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: space 6 is printed 1.2. With 0.2, as in the other examples, the first group
  has its printed focal length (121.0; 121.25 with 1.2) and the zoom gives 192 mm at the tele end
  instead of 195.
- The indices are printed with three decimals only.
- The printed focal lengths of the five groups follow from the table: 121 (calculated 120.98), -20.5
  (calculated -20.50), -77.44 (calculated -77.31), 49.8 (calculated 49.83), 53.3 (calculated 53.24)
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 17 elements, 80 mm

- lens: US4174153A/table-a-extended
- source: US4174153A
- example: Table A, longest focal length, with the added front lens in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Bolex International SA from the patent "Varifocal objective with focal length
adjustment". It has 17 elements with spherical surfaces only. The focal length is 80 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 740 | 3 | 1.517 / 64.17 | element 1 |
| 2 | infinity | 1 | air |  |
| 3 | 180.615 | 2.4 | 1.805 / 25.43 | element 2 |
| 4 | 48.094 | 5.65 | 1.607 / 59.46 | element 3 |
| 5 | 242.533 | 0.1 | air |  |
| 6 | 55.8 | 5.9 | 1.62 / 60.33 | element 4 |
| 7 | -1034.5 | 0.1 | air |  |
| 8 | 39.96 | 3.9 | 1.744 / 44.77 | element 5 |
| 9 | 81.34 | 27.801 | air |  |
| 10 | 126.36 | 1.2 | 1.691 / 54.71 | element 6 |
| 11 | 13.872 | 5.15 | air |  |
| 12 | -33.159 | 1 | 1.62 / 60.33 | element 7 |
| 13 | 18.364 | 3.1 | 1.805 / 25.43 | element 8 |
| 14 | 84 | 8.044 | air |  |
| 15 | -15.981 | 1 | 1.744 / 44.77 | element 9 |
| 16 | -59.82 | 1.733 | air |  |
| 17 | 108.104 | 3.383 | 1.62 / 60.33 | element 10 |
| 18 | -45.822 | 0.123 | air |  |
| 19 | 74.746 | 2.706 | 1.62 / 60.33 | element 11 |
| 20 | -113.16 | 1.23 | air |  |
| 21 | infinity | 6.15 | 1.517 / 64.17 | element 12 |
| 22 | infinity | 1.845 | air |  |
| 23 | infinity | 2.214 | air | stop |
| 24 | 36.455 | 3.505 | 1.62 / 60.33 | element 13 |
| 25 | -116.115 | 0.123 | air |  |
| 26 | 19.468 | 3.506 | 1.62 / 60.33 | element 14 |
| 27 | 42.28 | 4.92 | air |  |
| 28 | -20.498 | 2.645 | 1.847 / 23.83 | element 15 |
| 29 | 20.498 | 3.998 | air |  |
| 30 | 1124.045 | 4.059 | 1.713 / 53.83 | element 16 |
| 31 | -15.055 | 0.123 | air |  |
| 32 | 18.079 | 2.768 | 1.62 / 60.33 | element 17 |
| 33 | 69.946 | 13.546 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 13.546 | mm | 0.08 | printed | Table A, longest focal length, with the added front lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are round numbers: 7 and 56 without the added front lens and 80 with it.
  The table gives 7.42, 53.91 and 75.26. The image distance is the same at all three positions
  (13.60 to 13.62, printed 13.546), so the numbers of the table belong together.
- The patent prints no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 15 elements, 20.1 mm

- lens: US7016120B2/example-2
- source: US7016120B2
- example: Example 2, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "Objective and family of objectives". It has 15
elements with spherical surfaces only. The focal length is 20.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 139.24 | 6.3 | 1.69104 / 54.71 | element 1 |
| 3 | -530.88 | 7.5 | air |  |
| 4 | 60.866 | 2.8 | 1.54817 / 45.85 | element 2 |
| 5 | 25.667 | 10 | air |  |
| 6 | 82.343 | 2.75 | 1.48751 / 70.4 | element 3 |
| 7 | 20.388 | 10 | 1.80527 / 25.36 | element 4 |
| 8 | 30.505 | 12.83 | air |  |
| 9 | -29.854 | 2.6 | 1.80527 / 25.43 | element 5 |
| 10 | -392.42 | 4.002 | air |  |
| 11 | -83.536 | 8.95 | 1.48751 / 70.4 | element 6 |
| 12 | -47.657 | 0.25 | air |  |
| 13 | 87.852 | 8.2 | 1.71304 / 53.83 | element 7 |
| 14 | -49.403 | 2.6 | 1.67277 / 32.25 | element 8 |
| 15 | 33.497 | 6.63 | air |  |
| 16 | 57.461 | 5.5 | 1.78481 / 25.76 | element 9 |
| 17 | -128.64 | 18.588 | air |  |
| 18 | infinity | 20.39 | air |  |
| 19 | -51.955 | 2.6 | 1.69104 / 54.71 | element 10 |
| 20 | 165.48 | 7 | 1.49702 / 81.54 | element 11 |
| 21 | -35.227 | 0.8 | air |  |
| 22 | 1295.7 | 3.3 | 1.74956 / 34.95 | element 12 |
| 23 | 52.708 | 6.4 | 1.49702 / 81.54 | element 13 |
| 24 | -89.125 | 0.3 | air |  |
| 25 | 58.294 | 6.4 | 1.49702 / 81.54 | element 14 |
| 26 | -137.25 | 0.15 | air |  |
| 27 | 37.314 | 5 | 1.51682 / 64.17 | element 15 |
| 28 | 139.24 | 1.7 | air |  |
| 29 | infinity | 7.6 | air |  |
| 30 | infinity | 33 | 1.60863 / 46.44 |  |
| 31 | infinity | 13.2 | 1.51682 / 64.17 |  |
| 32 | infinity | 0.86 | air |  |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 0.011799 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.1 | mm | 0.0804 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

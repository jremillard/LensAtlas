# Camera lens, 14 elements, 39.84 mm

- lens: US7016120B2/example-1
- source: US7016120B2
- example: Example 1, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.84
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "Objective and family of objectives". It has 14
elements with spherical surfaces only. The focal length is 39.84 mm.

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
| 2 | 73.918 | 11 | 1.55235 / 63.46 | element 1 |
| 3 | -510.28 | 16 | air |  |
| 4 | 27.982 | 8.5 | 1.84676 / 23.83 | element 2 |
| 5 | 20.684 | 5.36 | air |  |
| 6 | 74.989 | 2.4 | 1.62299 / 58.02 | element 3 |
| 7 | 29.427 | 7.3 | air |  |
| 8 | -29.64 | 2 | 1.74402 / 44.85 | element 4 |
| 9 | 62.643 | 3.41 | air |  |
| 10 | infinity | 5.5 | 1.49702 / 81.54 | element 5 |
| 11 | -41.269 | 0.1 | air |  |
| 12 | 334.97 | 3.5 | 1.74956 / 34.82 | element 6 |
| 13 | 109.02 | 9.954 | air |  |
| 14 | 67.317 | 8 | 1.49702 / 81.54 | element 7 |
| 15 | -58.715 | 0.1 | air |  |
| 16 | 35.738 | 10 | 1.80819 / 22.76 | element 8 |
| 17 | 45.643 | 9 | air |  |
| 18 | infinity | 9.7 | air |  |
| 19 | -48.001 | 3.8 | 1.74956 / 35.28 | element 9 |
| 20 | 38.404 | 9 | 1.49702 / 81.54 | element 10 |
| 21 | -57.049 | 4.2 | air |  |
| 22 | -258.52 | 5 | 1.72053 / 34.71 | element 11 |
| 23 | 39.811 | 8.5 | 1.49702 / 81.54 | element 12 |
| 24 | -59.566 | 0.1 | air |  |
| 25 | 93.729 | 7 | 1.60314 / 60.64 | element 13 |
| 26 | -244.06 | 0.1 | air |  |
| 27 | 45.643 | 4.5 | 1.76206 / 40.1 | element 14 |
| 28 | -381.29 | 2.138 | air |  |
| 29 | infinity | 7.6 | air |  |
| 30 | infinity | 33 | 1.60863 / 46.44 |  |
| 31 | infinity | 13.2 | 1.51682 / 64.17 |  |
| 32 | infinity | 0.86 | air |  |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 0.000262 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.84 | mm | 0.159 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

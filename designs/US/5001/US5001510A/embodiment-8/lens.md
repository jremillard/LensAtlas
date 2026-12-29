# Camera lens, 6 elements, 38.915 mm

- lens: US5001510A/embodiment-8
- source: US5001510A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.915
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking system for TV image". It has 6
elements with spherical surfaces only. The focal length is 38.915 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.51633 / 64.15 |  |
| 2 | infinity | 2 | air |  |
| 3 | infinity | 2.8 | 1.51633 / 64.15 |  |
| 4 | infinity | 5.2 | air |  |
| 5 | 471.2135 | 3.69 | 1.72 / 43.7 | element 1 |
| 6 | -139.1864 | 0.15 | air |  |
| 7 | 43.7508 | 2.47 | 1.62041 / 60.27 | element 2 |
| 8 | 15.347 | 21.01 | air |  |
| 9 | 32.2817 | 10.8 | 1.8044 / 39.62 | element 3 |
| 10 | -45.5042 | 0.51 | air |  |
| 11 | infinity | 2.69 | air | stop |
| 12 | -24.6471 | 1.96 | 1.78472 / 25.71 | element 4 |
| 13 | 37.5067 | 2.05 | air |  |
| 14 | -24.1233 | 2.94 | 1.62041 / 60.27 | element 5 |
| 15 | -17.8994 | 0.6 | air |  |
| 16 | 182.0581 | 3.46 | 1.61272 / 58.75 | element 6 |
| 17 | -26.4501 | 12.9 | air |  |
| 18 | infinity | 2 | 1.51633 / 64.15 |  |
| 19 | infinity | 35.858997 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.915 | mm | 0.156 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

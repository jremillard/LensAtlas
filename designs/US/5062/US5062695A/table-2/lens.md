# Zoom projection lens, 10 elements, 100 mm

- lens: US5062695A/table-2
- source: US5062695A
- example: Table 2, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use
in a microfilm projection apparatus". It has 10 elements with spherical surfaces only. The focal
length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.245 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.89 | 1.98 | 1.6195 / 43.1 | element 1 |
| 2 | 44.62 | 1.38 | air |  |
| 3 | -220.52 | 1.81 | 1.72 / 50.3 | element 2 |
| 4 | 28.27 | 0.49 | air |  |
| 5 | 25.64 | 5.73 | 1.4931 / 83.6 | element 3 |
| 6 | -76.79 | 0.81 | air |  |
| 7 | 29.67 | 3.71 | 1.4875 / 70.4 | element 4 |
| 8 | 7022.96 | 0.54 | air |  |
| 9 | 26.65 | 3.5 | 1.4875 / 70.4 | element 5 |
| 10 | 88.13 | 2.7 | air |  |
| 11 | -39.49 | 6.72 | 1.8075 / 35.4 | element 6 |
| 12 | 19.38 | 3.62 | air |  |
| 13 | 102.01 | 3.56 | 1.62 / 36.3 | element 7 |
| 14 | -36.49 | 9.42 | air |  |
| 15 | -24.39 | 2.09 | 1.7725 / 49.8 | element 8 |
| 16 | 80.67 | 1.36 | air |  |
| 17 | 63.51 | 3.66 | 1.6129 / 37 | element 9 |
| 18 | -405.29 | 2.73 | air |  |
| 19 | 77.85 | 3.87 | 1.6129 / 37 | element 10 |
| 20 | -142.67 | 33.54 | air |  |
| 21 | infinity | 3.14 | 1.5168 / 64.2 |  |
| 22 | infinity | -11.075051 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 14, 20 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

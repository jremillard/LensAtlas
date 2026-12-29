# Zoom lens, 7 elements, 36 to 68 mm, f/3.5

- lens: US4579428A/example-1
- source: US4579428A
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.5
- half_field_deg: 31.9 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 36 to 68 mm at f/3.5, with a half field of 31.9 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 31.9 | 38.962 | 44.252536 |
| 2 | 49.477 | not given | 23.6 | 16.732 | 53.073118 |
| 3 | 68 | not given | 17.5 | 0.557 | 65.196157 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.889 | 2.2 | 1.7495 / 35 | element 1 |
| 2 | 25.69 | 8.03 | air |  |
| 3 | 313.691 | 2.5 | 1.6968 / 55.5 | element 2 |
| 4 | 41.912 | 3.58 | air |  |
| 5 | 36.338 | 3.85 | 1.7618 / 26.9 | element 3 |
| 6 | 96.561 | d6 | air |  |
| 7 | 41.575 | 5.43 | 1.6968 / 55.5 | element 4 |
| 8 | -147.457 | 0.2 | air |  |
| 9 | 25.664 | 4.1 | 1.6779 / 55.5 | element 5 |
| 10 | 88.569 | 4.54 | air |  |
| 11 | -87.097 | 3.52 | 1.78472 / 25.7 | element 6 |
| 12 | 20.811 | 6.29 | air |  |
| 13 | 178.809 | 4.01 | 1.56732 / 42.8 | element 7 |
| 14 | -29.038 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 49.477 | mm | 0.198 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

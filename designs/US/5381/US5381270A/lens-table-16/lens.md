# Zoom lens, 8 elements, 29.02 to 54.85 mm, f/3.8 to 6.6

- lens: US5381270A/lens-table-16
- source: US5381270A
- example: Lens table 16, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.02 to 54.85
- f_number: 3.8 to 6.6
- half_field_deg: 36.7 to 21.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Compact zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 29.02 to 54.85 mm at f/3.8 to 6.6, with a
half field of 36.7 to 21.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29.02 | 3.8 | 36.7 | 13.17 | 3.221138 |
| 2 | 39.8 | not given | not given | 7.55 | 13.976757 |
| 3 | 54.85 | 6.6 | 21.52 | 3.4 | 28.972967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.639 | 2.6 | 1.5927 / 35.3 | element 1 |
| 2 | 48.912 | 2.8 | air |  |
| 3 | -22.037 | 0.8 | 1.834 / 37.2 | element 2 |
| 4 | 55.905 | 3 | air |  |
| 5 | 23.832 | 4.5 | 1.8061 / 40.9 | element 3 |
| 6 | 9.95 | 4.1 | 1.61272 / 58.7 | element 4 |
| 7 | -44.581 | 0.1 | air |  |
| 8 | 29.104 | 2.5 | 1.61272 / 58.7 | element 5 |
| 9 | -29.104 | d9 | air |  |
| 10 | -39.664 | 3 | 1.54814 / 45.8 | element 6 |
| 11 | -20.129 | 0.5 | air |  |
| 12 | -66.333 | 0.8 | 1.713 / 53.9 | element 7 |
| 13 | 255.812 | 6.3 | air |  |
| 14 | -12.297 | 1 | 1.713 / 53.9 | element 8 |
| 15 | -42.017 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | lens table of Lens table 16 in text.md |
| f_2 | focal length | position 2 | 39.8 | mm | 0.159 | printed | lens table of Lens table 16 in text.md |
| f_3 | focal length | position 3 | 54.85 | mm | 0.219 | printed | lens table of Lens table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

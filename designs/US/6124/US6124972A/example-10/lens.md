# Zoom lens, 13 elements, 35.6 to 101.97 mm, f/3.6 to 4.6

- lens: US6124972A/example-10
- source: US6124972A
- example: Example 10, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.6 to 101.97
- f_number: 3.6 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having an image stabilizing
function". It has 13 elements with spherical surfaces only. The focal length is 35.6 to 101.97 mm at
f/3.6 to 4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 35.6 | 3.6 | not given | 2.5 | 14.5 | 9.3 | 40.035675 |
| 2 | 70 | not given | not given | 17.66 | 6.34 | 7.8 | 49.678714 |
| 3 | 101.97 | 4.6 | not given | 24.5 | 1.5 | 8.1 | 54.215479 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 61.24 | 8 | 1.51633 / 64.2 | element 2 |
| 3 | -134.3 | 0.2 | air |  |
| 4 | 37.37 | 4.8 | 1.6968 / 55.5 | element 3 |
| 5 | 91.27 | d5 | air |  |
| 6 | 57.75 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 14.23 | 4.4 | air |  |
| 8 | -46.08 | 1.2 | 1.6968 / 55.5 | element 5 |
| 9 | 33.37 | 1 | air |  |
| 10 | 26.83 | 2.9 | 1.84666 / 23.8 | element 6 |
| 11 | -323.36 | 1.5 | air |  |
| 12 | -23.12 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | -48.97 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 30.87 | 3.7 | 1.51633 / 64.2 | element 8 |
| 16 | -45.12 | 0.2 | air |  |
| 17 | 31.86 | 5.2 | 1.51633 / 64.2 | element 9 |
| 18 | -16.35 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | 202.89 | d19 | air |  |
| 20 | -53.43 | 3.3 | 1.60311 / 60.7 | element 11 |
| 21 | -19.1 | 0.2 | air |  |
| 22 | 56.4 | 3 | 1.6516 / 58.5 | element 12 |
| 23 | -78.57 | 5.2 | air |  |
| 24 | -18.51 | 1.5 | 1.8061 / 41 | element 13 |
| 25 | -72.51 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.6 | mm | 0.142 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 101.97 | mm | 0.408 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 14 elements, 108.73 to 163.09 mm, f/3.6 to 4.5

- lens: US5781349A/example-8
- source: US5781349A
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 108.73 to 163.09
- f_number: 3.6 to 4.5
- half_field_deg: 22.5 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 108.73 to 163.09 mm at f/3.6 to 4.5, with a half field of 22.5 to
15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d29 |
|---|---|---|---|---|---|
| 1 | 108.73 | 3.6 | 22.5 | 42.38 | 187.61281 |
| 2 | 135.91 | not given | not given | 25.53 | 216.596974 |
| 3 | 163.09 | 4.5 | 15.4 | 14.3 | 245.580284 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 310.26 | 6.23 | 1.51633 / 64.2 | element 1 |
| 2 | -5026.2 | 0.2 | air |  |
| 3 | 104.05 | 4.5 | 1.60311 / 60.7 | element 2 |
| 4 | 54.6 | 9.02 | air |  |
| 5 | 107.96 | 10.58 | 1.51633 / 64.2 | element 3 |
| 6 | -477.51 | 18.5 | air |  |
| 7 | 193.3 | 3 | 1.60311 / 60.7 | element 4 |
| 8 | 38.86 | 11.63 | air |  |
| 9 | -61.77 | 2.8 | 1.60311 / 60.7 | element 5 |
| 10 | 223.9 | 0.2 | air |  |
| 11 | 82.79 | 5.11 | 1.834 / 37.2 | element 6 |
| 12 | -3717.41 | d12 | air |  |
| 13 | infinity | 4.11 | air | stop |
| 14 | 284.69 | 5.74 | 1.6968 / 55.5 | element 7 |
| 15 | -165.89 | 3.47 | air |  |
| 16 | -59.23 | 3 | 1.7859 / 44.2 | element 8 |
| 17 | -80.13 | 0.52 | air |  |
| 18 | 117.58 | 5.56 | 1.51823 / 59 | element 9 |
| 19 | -445.97 | 16.97 | air |  |
| 20 | -161.61 | 2.97 | 1.8061 / 41 | element 10 |
| 21 | 104.1 | 2.12 | air |  |
| 22 | 107.88 | 7.81 | 1.497 / 81.6 | element 11 |
| 23 | -140.97 | 0.2 | air |  |
| 24 | 276.79 | 2.97 | 1.834 / 37.2 | element 12 |
| 25 | 131.43 | 2.66 | air |  |
| 26 | 1419.51 | 5.87 | 1.51633 / 64.2 | element 13 |
| 27 | -97.28 | 0.16 | air |  |
| 28 | -1325.52 | 5.8 | 1.51633 / 64.2 | element 14 |
| 29 | -104.08 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 108.73 | mm | 0.435 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 135.91 | mm | 0.544 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 163.09 | mm | 0.652 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

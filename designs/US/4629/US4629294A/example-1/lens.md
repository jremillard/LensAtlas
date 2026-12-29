# Zoom lens, 16 elements, 36 to 101.52 mm, f/3.5 to 4.5

- lens: US4629294A/example-1
- source: US4629294A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.52
- f_number: 3.5 to 4.5
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 36 to 101.52 mm at f/3.5 to 4.5, with a half field of 31 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d27 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 31 | 1.486 | 17.339 | 8 | 43.530005 |
| 2 | 65.5 | not given | not given | 14.982 | 7.894 | 3.95 | 55.085648 |
| 3 | 101.52 | 4.5 | 12 | 23.671 | 1.162 | 1.993 | 60.67972 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.567 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 54.048 | 8.12 | 1.62299 / 58.2 | element 2 |
| 3 | -212.429 | 0.1 | air |  |
| 4 | 36.051 | 3.97 | 1.60311 / 60.7 | element 3 |
| 5 | 68.695 | d5 | air |  |
| 6 | 73.638 | 1.3 | 1.883 / 40.8 | element 4 |
| 7 | 15.05 | 4.54 | air |  |
| 8 | -33.082 | 1.2 | 1.834 / 37.2 | element 5 |
| 9 | 62.238 | 0.1 | air |  |
| 10 | 30.3 | 4.43 | 1.84666 / 23.9 | element 6 |
| 11 | -26.31 | 1.22 | air |  |
| 12 | -19.835 | 1.2 | 1.834 / 37.2 | element 7 |
| 13 | -65.13 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 434.453 | 1.83 | 1.7725 / 49.6 | element 8 |
| 16 | -135.149 | 0.1 | air |  |
| 17 | 49.867 | 1.88 | 1.713 / 53.8 | element 9 |
| 18 | 202.354 | 0.1 | air |  |
| 19 | 31.388 | 6.15 | 1.6968 / 55.5 | element 10 |
| 20 | -22.35 | 1.54 | 1.8061 / 40.9 | element 11 |
| 21 | 210.093 | 2.1 | air |  |
| 22 | 674.739 | 1.79 | 1.84666 / 23.9 | element 12 |
| 23 | 29.493 | 1.2 | air |  |
| 24 | 382.767 | 1.78 | 1.72342 / 38 | element 13 |
| 25 | -112.961 | 1.87 | air |  |
| 26 | -172.025 | 1.85 | 1.72342 / 38 | element 14 |
| 27 | -45.51 | d27 | air |  |
| 28 | 888.558 | 3.09 | 1.62299 / 58.2 | element 15 |
| 29 | -33.529 | 5.58 | air |  |
| 30 | -28.631 | 1.4 | 1.8061 / 40.9 | element 16 |
| 31 | -50.991 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 65.5 | mm | 0.262 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101.52 | mm | 0.406 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

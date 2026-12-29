# Zoom lens, 19 elements, 28.71 to 205.03 mm, f/4.49 to 5.8

- lens: US6061186A/example-3
- source: US6061186A
- example: Example 3, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.71 to 205.03
- f_number: 4.49 to 5.8
- half_field_deg: 37 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 19 elements with spherical
surfaces only. The focal length is 28.71 to 205.03 mm at f/4.49 to 5.8, with a half field of 37 to
6.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d28 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.71 | 4.49 | 37 | 1 | 30 | 18.95 | 1.09 | 41.054955 |
| 2 | 76.72 | not given | not given | 32.67 | 12.76 | 15.82 | 7.95 | 55.906088 |
| 3 | 205.03 | 5.8 | 6.05 | 60.11 | 0.7 | 15.85 | 9.24 | 61.199139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.98 | 2.5 | 1.84665 / 23.8 | element 1 |
| 2 | 84.52 | 10.5 | 1.48749 / 70.2 | element 2 |
| 3 | -343.93 | 0.12 | air |  |
| 4 | 69.59 | 6 | 1.69679 / 55.5 | element 3 |
| 5 | 216.54 | d5 | air |  |
| 6 | 53.25 | 1.8 | 1.77249 / 49.6 | element 4 |
| 7 | 17.94 | 8.89 | air |  |
| 8 | -49 | 1.4 | 1.77249 / 49.6 | element 5 |
| 9 | 38.84 | 0.15 | air |  |
| 10 | 30.05 | 5.2 | 1.84665 / 23.8 | element 6 |
| 11 | -68.74 | 1.48 | air |  |
| 12 | -30.99 | 1.4 | 1.8348 / 42.7 | element 7 |
| 13 | -519.16 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 80.29 | 3 | 1.51633 / 64.2 | element 8 |
| 16 | -131.52 | 0.2 | air |  |
| 17 | 55.91 | 3.8 | 1.51453 / 54.7 | element 9 |
| 18 | -26.1 | 1.3 | 1.834 / 37.2 | element 10 |
| 19 | -66.48 | 0.2 | air |  |
| 20 | 18.74 | 3.3 | 1.51453 / 54.7 | element 11 |
| 21 | 45.21 | 1.2 | 1.834 / 37.2 | element 12 |
| 22 | 21.05 | d22 | air |  |
| 23 | 391.54 | 4.7 | 1.60342 / 38 | element 13 |
| 24 | -26.86 | 1.43 | air |  |
| 25 | -20.67 | 1.8 | 1.84665 / 23.8 | element 14 |
| 26 | -39.82 | 0.2 | air |  |
| 27 | 105.27 | 4.4 | 1.48749 / 70.2 | element 15 |
| 28 | -42.84 | d28 | air |  |
| 29 | 38.88 | 1.8 | 1.69679 / 55.5 | element 16 |
| 30 | 19.92 | 2.5 | 1.80518 / 25.4 | element 17 |
| 31 | 21.96 | 4.28 | air |  |
| 32 | 238.17 | 1.8 | 1.84665 / 23.8 | element 18 |
| 33 | 100.92 | 0.2 | air |  |
| 34 | 26.09 | 3.5 | 1.48749 / 70.2 | element 19 |
| 35 | 40.89 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.71 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 76.72 | mm | 0.307 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 205.03 | mm | 0.82 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

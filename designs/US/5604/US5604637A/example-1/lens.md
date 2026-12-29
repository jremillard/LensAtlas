# Zoom lens, 12 elements, 33.48 to 93.31 mm, f/4.21 to 7.14

- lens: US5604637A/example-1
- source: US5604637A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 33.48 to 93.31
- f_number: 4.21 to 7.14
- half_field_deg: 17.36 to 8.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 33.48 to 93.31 mm at f/4.21 to 7.14, with a half field of 17.36
to 8.97 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 | d22 |
|---|---|---|---|---|---|---|
| 1 | 33.48 | 4.21 | 17.36 | 77.12 | 7.44 | 47.108492 |
| 2 | 41.16 | not given | not given | 55.11 | 16.24 | 45.632457 |
| 3 | 49.23 | not given | not given | 39.43 | 25.86 | 43.644581 |
| 4 | 63.34 | not given | not given | 21.66 | 43.86 | 38.81186 |
| 5 | 93.31 | 7.14 | 8.97 | 2 | 88.13 | 21.083551 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1428.76 | 6.76 | 1.48749 / 70.4 | element 1 |
| 2 | -275.19 | 4.8 | air |  |
| 3 | 207.32 | 6 | 1.48749 / 70.4 | element 2 |
| 4 | 46.57 | 8 | air |  |
| 5 | 198.31 | 5 | 1.48749 / 70.4 | element 3 |
| 6 | 44.51 | 6.69 | air |  |
| 7 | 258.05 | 5 | 1.48749 / 70.4 | element 4 |
| 8 | 42.22 | 13 | air |  |
| 9 | 53.29 | 5.6 | 1.71736 / 29.5 | element 5 |
| 10 | 106.27 | d10 | air |  |
| 11 | 79.51 | 4.7 | 1.804 / 46.6 | element 6 |
| 12 | 38.89 | 9.07 | 1.48749 / 70.4 | element 7 |
| 13 | -174.55 | 0.2 | air |  |
| 14 | 45.91 | 16.09 | 1.62014 / 63.5 | element 8 |
| 15 | -54.09 | 27 | 1.6134 / 44.3 | element 9 |
| 16 | 18.81 | 4.62 | 1.48749 / 70.4 | element 10 |
| 17 | 76.76 | 2.27 | air |  |
| 18 | 139.08 | 3.21 | 1.54739 / 53.6 | element 11 |
| 19 | -79.51 | 1 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -50.43 | 6.37 | 1.72825 / 28.4 | element 12 |
| 22 | -50.43 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.48 | mm | 0.134 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 41.16 | mm | 0.165 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 49.23 | mm | 0.197 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 63.34 | mm | 0.253 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 93.31 | mm | 0.373 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

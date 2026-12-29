# Zoom projection lens, 14 elements, 100 to 154.34 mm, f/2.5 to 3

- lens: US6285509B1/example-4
- source: US6285509B1
- example: Example 4, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 154.34
- f_number: 2.5 to 3
- half_field_deg: 27.9 to 18.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and display apparatus
having the same". It has 14 elements with spherical surfaces only. The focal length is 100 to 154.34
mm at f/2.5 to 3, with a half field of 27.9 to 18.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.5 | 27.9 | 61.13 | 29.66 | 21.88 | 3.38 | 22.629825 |
| 2 | 118.18 | not given | not given | 36.56 | 33.09 | 18.45 | 19.22 | 22.630145 |
| 3 | 154.34 | 3 | 18.25 | 3.14 | 44.81 | 6.73 | 31.16 | 22.632163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1988.193 | 9.69 | 1.7725 / 49.6 | element 1 |
| 2 | -296.881 | 0.29 | air |  |
| 3 | 186.766 | 4.84 | 1.48749 / 70.2 | element 2 |
| 4 | 71.563 | 29.18 | air |  |
| 5 | -86.237 | 4.54 | 1.48749 / 70.2 | element 3 |
| 6 | 431.8 | 3.03 | air |  |
| 7 | 370.629 | 7.57 | 1.84666 / 23.8 | element 4 |
| 8 | -1187.571 | d8 | air | stop |
| 9 | 129.582 | 9.69 | 1.60311 / 60.6 | element 5 |
| 10 | -263.492 | 0.45 | air |  |
| 11 | 152.292 | 13.02 | 1.6968 / 55.5 | element 6 |
| 12 | -90.645 | 3.63 | 1.7552 / 27.5 | element 7 |
| 13 | -887.546 | d13 | air |  |
| 14 | -134.654 | 3.63 | 1.63854 / 55.4 | element 8 |
| 15 | 87.77 | 2.97 | air |  |
| 16 | 166.658 | 6.66 | 1.6968 / 55.5 | element 9 |
| 17 | -963.346 | 3.63 | 1.80518 / 25.4 | element 10 |
| 18 | 273.134 | d18 | air |  |
| 19 | -240.499 | 13.63 | 1.6968 / 55.5 | element 11 |
| 20 | -96.487 | 6.96 | air |  |
| 21 | -62.03 | 7.57 | 1.74077 / 27.8 | element 12 |
| 22 | -85.5 | 1.57 | air |  |
| 23 | -236.107 | 12.11 | 1.6968 / 55.5 | element 13 |
| 24 | -106.664 | d24 | air |  |
| 25 | 174.522 | 16.65 | 1.6968 / 55.5 | element 14 |
| 26 | -946.85 | 4.54 | air |  |
| 27 | infinity | 90.84 | 1.51633 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 118.18 | mm | 0.473 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 154.34 | mm | 0.617 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

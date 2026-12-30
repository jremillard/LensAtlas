# Zoom lens, 12 elements, 100 to 158.06 mm, f/2.31 to 3

- lens: US6285509B1/example-3
- source: US6285509B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 158.06
- f_number: 2.31 to 3
- half_field_deg: 25.15 to 16.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and display apparatus having the
same". It has 12 elements with spherical surfaces only. The focal length is 100 to 158.06 mm at
f/2.31 to 3, with a half field of 25.15 to 16.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 2.31 | 25.15 | 38.59 | 27.71 | 36.45 | 2.76 | 26.54829 |
| 2 | 124.72 | not given | not given | 18.32 | 41.43 | 29.19 | 16.57 | 26.54242 |
| 3 | 158.06 | 3 | 16.15 | 3.01 | 60.14 | 13.35 | 28.99 | 26.551908 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.239 | 15.07 | 1.60311 / 60.6 | element 1 |
| 2 | -491.879 | 0.55 | air |  |
| 3 | 179.892 | 4.41 | 1.51633 / 64.1 | element 2 |
| 4 | 55.314 | 28.35 | air |  |
| 5 | -74.931 | 4.13 | 1.51633 / 64.1 | element 3 |
| 6 | 291.815 | 0.1 | air |  |
| 7 | 131.408 | 7.17 | 1.80518 / 25.4 | element 4 |
| 8 | 352.793 | d8 | air |  |
| 9 | 231.211 | 7.99 | 1.834 / 37.2 | element 5 |
| 10 | -221.515 | 0.48 | air |  |
| 11 | 413.645 | 15.16 | 1.72 / 50.2 | element 6 |
| 12 | -55.333 | 3.31 | 1.76182 / 26.5 | element 7 |
| 13 | -323.885 | d13 | air | stop |
| 14 | -98.34 | 3.31 | 1.48749 / 70.2 | element 8 |
| 15 | 140.889 | d15 | air |  |
| 16 | -153.499 | 19.3 | 1.6968 / 55.5 | element 9 |
| 17 | -54.452 | 4.96 | 1.80518 / 25.4 | element 10 |
| 18 | -94.141 | 0.83 | air |  |
| 19 | 3043.936 | 12.4 | 1.63854 / 55.4 | element 11 |
| 20 | -199.501 | d20 | air |  |
| 21 | 163.968 | 17.37 | 1.63854 / 55.4 | element 12 |
| 22 | -21522.17 | 25.52 | air |  |
| 23 | infinity | 82.7 | 1.51633 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 158.06 | mm | 0.632 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Misprint corrected: the radius of surface 10 is printed as -21.515 and taken as -221.515 (one
  digit lost). As printed, the focal lengths do not follow from the table. With this change they do,
  and the image distance is the same at both ends of the zoom.
- Misprint corrected: the space 8 of the middle position is printed as 20.45 and taken as 18.32.
  Only then the length of the lens (all four spaces add up to 105.5), the printed focal length
  124.72 and the image distance agree with the other positions.

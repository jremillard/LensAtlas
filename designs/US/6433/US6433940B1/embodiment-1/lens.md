# Zoom lens, 11 elements, 39.319 to 164.382 mm, f/4.96 to 13.07

- lens: US6433940B1/embodiment-1
- source: US6433940B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.319 to 164.382
- f_number: 4.96 to 13.07
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 11 elements
and 2 aspheric surfaces. The focal length is 39.319 to 164.382 mm at f/4.96 to 13.07. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.3194 | 4.96 | not given | 3.68833 | 12.35471 | 8.28699 |
| 2 | 80.13121 | 8.1 | not given | 12.56033 | 5.79428 | 30.85166 |
| 3 | 164.38211 | 13.07 | not given | 19.76177 | 1.33706 | 72.96047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.1529 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -54.4078 | 0.2 | air |  |
| 3 | 25.5545 | 2.4215 | 1.497 / 81.54 | element 2 |
| 4 | -133.2312 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -16.9867 | 1 | 1.7725 / 49.6 | element 3 |
| 7 | 8.7422 | 3.3565 | 1.69895 / 30.13 | element 4 |
| 8 | -73.0473 | 0.2 | air |  |
| 9 | 29.0257 | 3.124 | 1.58913 / 61.28 | element 5 |
| 10 | -19.3609 | 0.7401 | air | asphere |
| 11 | -26.5554 | 1 | 1.80518 / 25.42 | element 6 |
| 12 | 26.5554 | 3.6355 | 1.6968 / 55.53 | element 7 |
| 13 | -14.6956 | d13 | air |  |
| 14 | -38.2626 | 0.25 | 1.5254 / 51.76 | element 8, asphere |
| 15 | -47.4401 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | 47.4401 | 0.1 | air |  |
| 17 | 33.3286 | 3.5615 | 1.80518 / 25.42 | element 10 |
| 18 | -194.2847 | 4.5514 | air |  |
| 19 | -14.6422 | 1.5 | 1.6968 / 55.53 | element 11 |
| 20 | -490.6813 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.125 | 7.5359E-05 | 2.0463E-07 | 3.2548E-09 | -2.9785E-10 |
| 14 | -5.1715 | 3.2714E-05 | 6.986E-08 | -9.0299E-10 | 1.3124E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3194 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 80.13121 | mm | 0.321 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 164.38211 | mm | 0.658 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

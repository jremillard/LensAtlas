# Zoom lens, 10 elements, 3.76 to 74.1 mm, f/1.7 to 3.26

- lens: US6710932B2/embodiment-1
- source: US6710932B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.76 to 74.1
- f_number: 1.7 to 3.26
- half_field_deg: 5.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system with
temperature compensation function and video camera using the same". It has 10 elements and one
aspheric surface. The focal length is 3.76 to 74.1 mm at f/1.7 to 3.26, with a half field of 5.57
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.76 | 1.7 | 5.57 | 0.698 | 20.883 | 10.803 | 4 | 4.53411 |
| 2 | 27.3 | not given | not given | 16.462 | 5.118 | 5.497 | 9.306 | 4.506593 |
| 3 | 74.1 | 3.26 | not given | 20.567 | 1.014 | 12.043 | 2.76 | 4.541722 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.047 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 24.124 | 5.45 | 1.60311 / 60.6 | element 2 |
| 3 | -115.16 | 0.15 | air |  |
| 4 | 20.415 | 3 | 1.62041 / 60.4 | element 3 |
| 5 | 51.876 | d5 | air |  |
| 6 | 45.627 | 0.7 | 1.8061 / 40.8 | element 4 |
| 7 | 6.608 | 2.529 | air |  |
| 8 | -8.646 | 0.7 | 1.72 / 50.5 | element 5 |
| 9 | 6.283 | 2.4 | 1.80518 / 25.4 | element 6 |
| 10 | 92.981 | d10 | air |  |
| 11 | infinity | 0.85 | air | stop |
| 12 | 9.332 | 2.9 | 1.49176 / 57.6 | element 7, asphere |
| 13 | 89.083 | d13 | air |  |
| 14 | 30.888 | 1.5 | 1.49176 / 57.6 | element 8 |
| 15 | 26.841 | 0.5 | air |  |
| 16 | 11 | 0.7 | 1.84666 / 23.8 | element 9 |
| 17 | 5.585 | 3.1 | 1.6968 / 55.6 | element 10 |
| 18 | -37.41 | d18 | air |  |
| 19 | infinity | 2.16 | 1.51633 / 64.3 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 12 | -1.41242 | -1.16009E-04 | -3.17744E-09 | -4.61887E-09 | 7.78337E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.76 | mm | 0.015 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 27.3 | mm | 0.109 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 74.1 | mm | 0.296 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

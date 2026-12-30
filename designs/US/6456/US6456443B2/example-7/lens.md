# Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.73 to 3.6

- lens: US6456443B2/example-7
- source: US6456443B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 10.5
- f_number: 2.73 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2 aspheric surfaces. The focal length is 5.4 to 10.5 mm at f/2.73 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.73 | not given | 10.621 | 1 | 2.023732 |
| 2 | 7.5 | 3.1 | not given | 5.34 | 3.398 | 2.035675 |
| 3 | 10.5 | 3.6 | not given | 1.5 | 6.919 | 1.995388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.718 | 0.65 | 1.7545 / 51.57 | element 1 |
| 2 | 6.639 | 1.307 | air |  |
| 3 | 11.594 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 5.294 | 1.465 | air |  |
| 5 | 6.937 | 1.858 | 1.84759 / 26.85 | element 3 |
| 6 | 10.034 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 6.969 | 2.905 | 1.85 / 40.04 | element 4 |
| 9 | -11.743 | 0.21 | air |  |
| 10 | -8.399 | 1.855 | 1.72131 / 25.51 | element 5 |
| 11 | 5.522 | 0.4 | air |  |
| 12 | 11.032 | 2.012 | 1.7545 / 51.57 | element 6 |
| 13 | -21.657 | d13 | air |  |
| 14 | 8.536 | 3.241 | 1.5251 / 56.38 | element 7, asphere |
| 15 | 29.006 | 0.676 | air |  |
| 16 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.5342E-04 | 7.1258E-07 | 3.3647E-07 |
| 14 | 0 | -2.3473E-04 | 4.3912E-06 | 1.0409E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.037 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 10.5 | mm | 0.052 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

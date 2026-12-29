# Zoom lens, 8 elements, 4.43 to 25.82 mm, f/2.58 to 6.98

- lens: US8169710B2/example-2
- source: US8169710B2
- example: Numerical Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 25.82
- f_number: 2.58 to 6.98
- half_field_deg: 41.34 to 8.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 8
elements and 9 aspheric surfaces. The focal length is 4.43 to 25.82 mm at f/2.58 to 6.98, with a
half field of 41.34 to 8.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given for every position. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.92.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.58 | 41.34 | 17 | 0.7 | 3.8 | 2.715 |
| 2 | 10.7 | not given | not given | 4.984 | 1.589 | 7.245 | 4.754 |
| 3 | 25.82 | 6.98 | 8.59 | 0.411 | 3.411 | 19.576 | 4.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.994 | 1 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 3.807 | 2.5 | air | asphere |
| 3 | 9.707 | 1.3 | 1.92286 / 20.88 | element 2, asphere |
| 4 | 14.95 | d4 | air | asphere |
| 5 | 6.346 | 1.165 | 1.82114 / 24.06 | element 3, stop, asphere |
| 6 | 9.371 | 0.15 | air | asphere |
| 7 | 5.587 | 0.78 | 1.84666 / 23.78 | element 4 |
| 8 | 3.6 | 2.305 | 1.497 / 81.61 | element 5 |
| 9 | -10.11 | d9 | air |  |
| 10 | 8.998 | 0.561 | 1.58913 / 61.25 | element 6, asphere |
| 11 | -12.85 | 0.599 | 1.7495 / 35.04 | element 7 |
| 12 | 4.852 | d12 | air |  |
| 13 | -246.253 | 1.55 | 1.82114 / 24.06 | element 8, asphere |
| 14 | -15.162 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.72 | air |  |
| 17 | infinity | 0.5 | 1.55671 / 58.562 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.25589E-03 | 3.61903E-05 | -5.8134E-07 | 3.6124E-09 |
| 2 | -0.57495 | -1.83831E-03 | -8.23173E-06 | 2.62835E-06 | -9.48249E-08 |
| 3 | 0.250169 | -4.11688E-04 | -3.91304E-06 | 1.28939E-06 | -1.82199E-08 |
| 4 | 0 | -4.37627E-04 | 1.38552E-06 | 1.01524E-06 | -1.05279E-08 |
| 5 | 0 | 8.09997E-04 | 2.11325E-05 | 1.2159E-06 | -3.57685E-08 |
| 6 | 0 | 1.60122E-03 | 3.98301E-05 | 2.17439E-06 | -9.11073E-08 |
| 10 | 0 | -4.9115E-04 | -2.90842E-05 | 2.68933E-06 | -4.32686E-07 |
| 13 | 0 | 7.17511E-04 | -2.30511E-05 | 5.17896E-07 | -1.25803E-24 |
| 14 | 0 | 8.66618E-04 | -2.7035E-05 | 5.66239E-07 | -4.28697E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 25.82 | mm | 0.103 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
- Rays near the edge of the pupil do not reach the focus at position 2 with the printed numbers and
  F-number. A number may be misprinted in the patent.
- Field: the plots of the patent are labelled up to this height for every position.

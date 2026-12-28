# Camera lens, 9 elements, 12.306 mm, f/1.85

- lens: US10401593B2/example-4
- source: US10401593B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.306
- f_number: 1.85
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 12.306 mm at f/1.85, with a half field of 24.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.32605 | 1.083 | 1.59551 / 39.24 | element 1 |
| 2 | 9.95449 | 2.364 | air |  |
| 3 | 27.75421 | 2.5 | 1.56867 / 58.27 | element 2, asphere |
| 4 | 8.15865 | 7.782 | air | asphere |
| 5 | 30.03253 | 4.19 | 1.8515 / 40.78 | element 3 |
| 6 | -19.04516 | 1.947 | 1.51742 / 52.43 | element 4 |
| 7 | 12152868.5454 | 10.044 | air |  |
| 8 | infinity | 1.16 | air | stop |
| 9 | 18.14911 | 3.563 | 1.7725 / 49.6 | element 5 |
| 10 | -105.13419 | 0.619 | air |  |
| 11 | 144.23785 | 1 | 1.84666 / 23.78 | element 6 |
| 12 | 13.11875 | 1.36 | air |  |
| 13 | -100 | 4.061 | 1.618 / 63.33 | element 7 |
| 14 | -8.37026 | 1 | 1.85026 / 32.27 | element 8 |
| 15 | -16.45248 | 0.1 | air |  |
| 16 | 30.75252 | 7 | 1.8515 / 40.78 | element 9 |
| 17 | -69.9777 | 13 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.839 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.1684043E-20 | 2.8580317E-05 | 1.0933266E-05 | -3.941442E-06 | -3.0942845E-07 | 1.7176164E-07 | -5.5695235E-09 |
| 4 | 0 | -2.7755576E-18 | -5.7408451E-04 | 6.2225531E-04 | -3.0008983E-04 | 3.3980995E-05 | 1.7782192E-05 | -5.6261782E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -2.9267721E-09 | 4.8796545E-10 | -1.5224301E-11 | -1.1405809E-11 | 1.3987927E-12 | 1.3091627E-13 | -2.24006E-14 |
| 4 | -1.1178004E-07 | 2.309575E-07 | -1.4725651E-08 | -4.6505765E-09 | 4.8765505E-10 | 5.0623508E-11 | -6.7515145E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -7.5684471E-16 | 1.5747319E-16 | 1.7647928E-18 | -4.2486411E-19 |
| 4 | -2.8627614E-13 | 4.4722692E-14 | 6.6073596E-16 | -1.1620259E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.306 | mm | 0.0492 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

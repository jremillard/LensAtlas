# Wide-angle lens, 5 elements, 2.651 mm, f/2.56

- lens: US9606334B2/example-6
- source: US9606334B2
- example: Example 6, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.651
- f_number: 2.56
- half_field_deg: 54.53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 5 elements and 7 aspheric surfaces. The focal length is 2.651 mm at f/2.56, with a half field
of 54.53 degrees.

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
- Half field: 54.531 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.6577 | 1 | 1.5345 / 55.7 | element 1 |
| 2 | 3.4693 | 1.3 | air | asphere |
| 3 | 11.355 | 1 | 1.5345 / 55.7 | element 2, asphere |
| 4 | 3.3249 | 3.58 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.6849 | 2.87 | 1.5345 / 55.7 | element 3, asphere |
| 7 | -4.8294 | 1.02 | air | asphere |
| 8 | 6.5134 | 2.3 | 1.5345 / 55.7 | element 4, asphere |
| 9 | -2.8574 | 0.18 | air | asphere |
| 10 | -2.784 | 1 | 1.94595 / 18 | element 5 |
| 11 | -8.9946 | 0.2 | air |  |
| 12 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 13 | infinity | 1.73 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 1.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.44682E-04 | 3.14019E-08 | 8.19535E-13 | 1.58276E-17 | 2.4435E-22 |
| 3 | 0 | 8.37611E-04 | -1.40781E-07 | -4.49003E-12 | -8.27799E-17 | 0 |
| 4 | 0 | 9.33589E-04 | 1.12965E-07 | 2.21873E-12 | 3.21265E-17 | 2.4435E-22 |
| 6 | 0 | -2.81468E-03 | -5.24099E-07 | -4.95193E-12 | -3.60166E-17 | 0 |
| 7 | 0 | 2.8417E-03 | 4.50004E-07 | 4.79669E-12 | 3.81336E-17 | 0 |
| 8 | 0 | 3.39812E-03 | -1.26824E-07 | -1.68209E-13 | 9.00907E-18 | 0 |
| 9 | 0 | 5.61358E-03 | 5.74159E-08 | -4.58356E-13 | -1.51975E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.651 | mm | 0.0106 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.765 | mm | 0.0151 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

# Wide-angle lens, 14 elements, 12.22 mm, f/1.41

- lens: US10114200B2/example-13
- source: US10114200B2
- example: Example 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.22
- f_number: 1.41
- half_field_deg: 46.26
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical
apparatus including the same". It has 14 elements and 5 aspheric surfaces. The focal length is 12.22
mm at f/1.41, with a half field of 46.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.255 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 1.5 | 1.6935 / 53.21 | element 1 |
| 2 | 13.167 | 6.25 | air |  |
| 3 | 16.098 | 1.5 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 10.905 | 2.73 | air | asphere |
| 5 | 54.248 | 3.41 | 2.001 / 29.13 | element 3 |
| 6 | -75.122 | 0.68 | air |  |
| 7 | 93.731 | 3.44 | 2.001 / 29.13 | element 4 |
| 8 | -36.465 | 1 | 1.54814 / 45.79 | element 5 |
| 9 | 16.566 | 7.86 | air |  |
| 10 | -19.643 | 1.2 | 1.85478 / 24.8 | element 6 |
| 11 | 879.391 | 4 | 1.72 / 43.69 | element 7 |
| 12 | -21.663 | 1.38 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 104.934 | 3.5 | 1.91082 / 35.25 | element 8 |
| 15 | -34.726 | 0.4 | air |  |
| 16 | 36.885 | 5.93 | 1.437 / 95.1 | element 9 |
| 17 | -21.076 | 1.2 | 2.001 / 29.13 | element 10 |
| 18 | -30 | 4.4 | air |  |
| 19 | -46.884 | 2 | 1.8061 / 40.88 | element 11, asphere |
| 20 | -22.514 | 0.4 | air |  |
| 21 | -44.553 | 1 | 1.80518 / 25.42 | element 12 |
| 22 | 21.983 | 7.49 | air |  |
| 23 | 40.051 | 5.4 | 1.6935 / 53.21 | element 13, asphere |
| 24 | -20.046 | 0.4 | air | asphere |
| 25 | -42.305 | 2 | 1.84666 / 23.78 | element 14 |
| 26 | -47.276 | 11.35 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.15321E-04 | 6.74789E-07 | -2.02453E-09 |
| 4 | -1.199 | -1.89475E-04 | 7.86895E-07 | -2.24144E-09 |
| 19 | 0 | -3.76948E-05 | 2.87051E-08 | 0 |
| 23 | 0 | -6.59625E-06 | 3.3529E-09 | 7.61971E-13 |
| 24 | 0 | 2.69835E-05 | -3.17904E-08 | 1.35926E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.22 | mm | 0.0489 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.255 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

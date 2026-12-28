# Camera lens, 14 elements, 35 mm, f/1.42

- lens: US12007538B2/example-2
- source: US12007538B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 1.42
- half_field_deg: 31.72
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
image pickup system". It has 14 elements and 5 aspheric surfaces. The focal length is 35 mm at
f/1.42, with a half field of 31.72 degrees.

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
- Half field: 31.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 393.973 | 1.8 | 1.76146 / 26.7 | element 1 |
| 2 | 30 | 4.41 | air |  |
| 3 | 57.234 | 9 | 2.0007 / 26.5 | element 2 |
| 4 | -104.06 | 1.5 | 1.52585 / 72.5 | element 3 |
| 5 | 103.589 | 5 | air |  |
| 6 | -93.404 | 1.5 | 1.63578 / 26.8 | element 4 |
| 7 | 95.714 | 5 | air |  |
| 8 | 59.637 | 5 | 1.71691 / 55.3 | element 5 |
| 9 | -1450.385 | 5 | air |  |
| 10 | -36.652 | 2 | 1.61431 / 30.7 | element 6 |
| 11 | 66.957 | 9.03 | 1.71319 / 55.5 | element 7 |
| 12 | -46.814 | 5 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 32.143 | 9.23 | 1.75174 / 49.8 | element 8, asphere |
| 15 | -240.936 | 0.1 | air |  |
| 16 | 39.77 | 3.66 | 1.95906 / 17.5 | element 9 |
| 17 | 76.257 | 1.5 | 1.86401 / 24.2 | element 10 |
| 18 | 30 | 12.53 | air | asphere |
| 19 | -27.809 | 1.5 | 1.86215 / 24.2 | element 11 |
| 20 | 1178.548 | 0.1 | air |  |
| 21 | 72.545 | 6.87 | 1.72916 / 54.7 | element 12, asphere |
| 22 | -23.987 | 2 | air | asphere |
| 23 | -41.194 | 5 | 1.43855 / 92.4 | element 13 |
| 24 | -22.027 | 0.73 | air |  |
| 25 | -29.463 | 1.5 | 2.001 / 29.1 | element 14, asphere |
| 26 | -195.679 | 10.8 | air |  |
| 27 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 1.3789E-06 | -9.06512E-10 | -1.68467E-13 | -8.20139E-15 |
| 18 | 0 | 9.15855E-06 | 1.25831E-08 | 1.12976E-10 | 0 |
| 21 | 0 | -7.22718E-06 | 4.44789E-08 | 0 | 0 |
| 22 | 0 | 1.39011E-05 | 8.18237E-09 | 1.22363E-10 | 0 |
| 25 | 1.73774 | -8.5368E-07 | -3.99618E-10 | -1.10778E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.86 | mm | 0.0514 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.72 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

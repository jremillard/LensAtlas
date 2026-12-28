# Telephoto lens, 20 elements, 586.48 mm, f/4.13

- lens: US10168510B2/data-2
- source: US10168510B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 586.48
- f_number: 4.13
- half_field_deg: 2.11
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Imaging optical system having specified
relationship between focal length, abbe number, and partial dispersion ratio, and imaging apparatus
having the same". It has 20 elements and 4 aspheric surfaces. The focal length is 586.48 mm at
f/4.13, with a half field of 2.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 590.4 | 13.65 | 1.497 / 81.5 | element 1, asphere |
| 2 | -540.113 | 0.35 | air |  |
| 3 | 90.753 | 18.21 | 1.43875 / 94.9 | element 2 |
| 4 | 140.939 | 16.47 | air |  |
| 5 | 140.724 | 13.04 | 1.43875 / 94.9 | element 3 |
| 6 | 507.046 | 5 | air |  |
| 7 | 128.623 | 14.37 | 1.43875 / 94.9 | element 4 |
| 8 | 7925.27 | 5 | air |  |
| 9 | 7665.05 | 4.6 | 1.72916 / 54.7 | element 5, asphere |
| 10 | 50.682 | 17.6 | 1.43875 / 94.9 | element 6 |
| 11 | 169.75 | 7.24 | air |  |
| 12 | 71.493 | 10.27 | 1.43875 / 94.9 | element 7 |
| 13 | 132.816 | 11.63 | air |  |
| 14 | 2810.602 | 3 | 1.497 / 81.5 | element 8 |
| 15 | 94.919 | 50.65 | air |  |
| 16 | infinity | 10.5 | air | stop |
| 17 | 75.3 | 2 | 1.883 / 40.8 | element 9 |
| 18 | 39.936 | 10.98 | 1.51823 / 58.9 | element 10 |
| 19 | -140.628 | 2.15 | air |  |
| 20 | 116.258 | 7.57 | 1.65412 / 39.7 | element 11, asphere |
| 21 | -45.607 | 2 | 1.883 / 40.8 | element 12 |
| 22 | 98.306 | 5.16 | air |  |
| 23 | 75.373 | 5.06 | 1.84666 / 23.9 | element 13 |
| 24 | -54.47 | 2 | 1.883 / 40.8 | element 14 |
| 25 | 36.149 | 3.91 | air |  |
| 26 | -138.09 | 2.5 | 1.883 / 40.8 | element 15 |
| 27 | 108.246 | 3.54 | air |  |
| 28 | 43.972 | 9.51 | 1.6134 / 44.3 | element 16, asphere |
| 29 | -36.501 | 2 | 1.59522 / 67.7 | element 17 |
| 30 | 69.973 | 6.32 | air |  |
| 31 | 58.673 | 10.57 | 1.6134 / 44.3 | element 18 |
| 32 | -35.764 | 0.1 | 1.92286 / 18.9 | element 19 |
| 33 | -52.939 | 2.5 | 1.59522 / 67.7 | element 20 |
| 34 | -168.2 | 2.5 | air |  |
| 35 | infinity | 2 | 1.51633 / 64.1 |  |
| 36 | infinity | 59.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.49144E-09 | -1.55397E-13 | 0 |
| 9 | 0 | -3.65911E-08 | -1.65327E-12 | 0 |
| 20 | 0 | 1.99203E-06 | 8.49947E-10 | 2.1029E-12 |
| 28 | 0 | -2.90452E-06 | 4.02307E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 586.48 | mm | 2.35 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 63.1 | mm | 0.293 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.11 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

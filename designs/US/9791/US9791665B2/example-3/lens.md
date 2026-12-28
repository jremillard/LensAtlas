# Camera lens, 11 elements, 16.424 mm, f/1.85

- lens: US9791665B2/example-3
- source: US9791665B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.424
- f_number: 1.85
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 16.424 mm at f/1.85, with a half field of
41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.32311 | 1.3 | 1.59282 / 68.62 | element 1 |
| 2 | 15.40457 | 4.177 | air |  |
| 3 | 20.80285 | 1.3 | 1.5067 / 70.54 | element 2 |
| 4 | 12.66419 | 4.641 | air | asphere |
| 5 | 17.93482 | 1.3 | 1.59282 / 68.62 | element 3 |
| 6 | 13.12611 | 12.011 | air |  |
| 7 | 39.01085 | 2.549 | 1.84139 / 24.56 | element 4 |
| 8 | 811.62123 | 3.916 | air |  |
| 9 | 31.34519 | 4.566 | 1.497 / 81.61 | element 5 |
| 10 | -27.06072 | 0.15 | air |  |
| 11 | 272.07135 | 1.3 | 1.713 / 53.94 | element 6 |
| 12 | 36.8938 | 2.343 | air |  |
| 13 | infinity | 3.426 | air | stop |
| 14 | -15.85819 | 1.3 | 1.68893 / 31.16 | element 7 |
| 15 | 28.46829 | 4.922 | 1.43875 / 94.94 | element 8 |
| 16 | -22.22051 | 0.275 | air |  |
| 17 | 30.71096 | 4.966 | 1.55332 / 71.68 | element 9 |
| 18 | -28.25748 | 0.15 | air |  |
| 19 | 68.26526 | 2.555 | 1.67 / 51.63 | element 10 |
| 20 | -82.72755 | 1 | air | asphere |
| 21 | 28.5128 | 1.3 | 1.49831 / 65.13 | element 11 |
| 22 | 17.19427 | 22.553 | air |  |
| 23 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 3.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -4.1271169E-05 | -1.7556504E-07 | 8.8288331E-09 | -4.4181124E-10 | 8.3803198E-12 | -8.3566891E-14 | 4.245488E-16 |
| 20 | 0 | 3.3353055E-05 | -3.0710009E-07 | 8.7384912E-09 | -1.167823E-10 | 5.0644025E-13 | 3.5530293E-15 | -1.6294666E-17 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -8.9623284E-19 | 7.3889173E-23 |
| 20 | -3.0349552E-19 | 1.7206516E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.424 | mm | 0.0657 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 27.203 | mm | 0.109 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

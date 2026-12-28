# Camera lens, 10 elements, 16.31 mm, f/2.85

- lens: US11137584B2/example-1
- source: US11137584B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.31
- f_number: 2.85
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 16.31 mm at f/2.85, with a half field of
44.1 degrees.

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
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.985 | 0.99 | 1.52249 / 59.83 | element 1 |
| 2 | 9.049 | 4.82 | air |  |
| 3 | 26.709 | 1 | 1.51633 / 64.06 | element 2, asphere |
| 4 | 12.66 | 7.05 | air | asphere |
| 5 | 20.294 | 2.49 | 1.7725 / 49.6 | element 3 |
| 6 | -159.552 | 2.49 | air |  |
| 7 | infinity | 1.99 | air | stop |
| 8 | -180.166 | 1.87 | 2.00069 / 25.46 | element 4 |
| 9 | -15.738 | 1 | 1.673 / 38.26 | element 5 |
| 10 | -72.853 | 0.89 | air |  |
| 11 | -17.452 | 1.49 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -11.035 | 0.39 | air | asphere |
| 13 | -13.674 | 1.36 | 1.80518 / 25.42 | element 7 |
| 14 | 24.921 | 5.49 | 1.59522 / 67.73 | element 8 |
| 15 | -11.886 | 3.07 | air |  |
| 16 | 234.089 | 3 | 1.816 / 46.62 | element 9 |
| 17 | -38.338 | 2.82 | air |  |
| 18 | -21.997 | 3.42 | 1.62588 / 35.7 | element 10 |
| 19 | -100.885 | 10.86 | air |  |
| 20 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.2633281E-05 | 1.0592633E-06 | -1.9635288E-08 | 1.0001805E-10 |
| 4 | 0 | -1.5412787E-04 | 7.7711815E-07 | -3.8164057E-08 | 2.0686376E-10 |
| 11 | 0 | -2.039642E-04 | -5.6370966E-07 | -2.1011674E-08 | 1.535879E-09 |
| 12 | 0 | 1.0356481E-05 | -1.015386E-06 | 5.1433658E-09 | 1.3335325E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.31 | mm | 0.0652 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.77 | mm | 0.0551 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

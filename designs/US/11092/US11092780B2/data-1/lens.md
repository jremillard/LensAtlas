# Camera lens, 15 elements, 83 mm, f/1.24

- lens: US11092780B2/data-1
- source: US11092780B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83
- f_number: 1.24
- half_field_deg: 14.61
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 15 elements and one aspheric surface. The focal length
is 83 mm at f/1.24, with a half field of 14.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.275 | 4.07 | 1.80809 / 22.8 | element 1 |
| 2 | 151.142 | 0.4 | air |  |
| 3 | 63.222 | 14.28 | 1.497 / 81.5 | element 2 |
| 4 | -341.659 | 2.8 | 1.65412 / 39.7 | element 3 |
| 5 | 58.534 | 16.39 | air |  |
| 6 | 46.793 | 9.64 | 1.76385 / 48.5 | element 4 |
| 7 | 185.232 | 0.4 | air |  |
| 8 | 45.601 | 7.74 | 1.59522 / 67.7 | element 5 |
| 9 | 124.419 | 4.63 | air |  |
| 10 | 91.507 | 2 | 1.85478 / 24.8 | element 6, asphere |
| 11 | 29.71 | 10.32 | air |  |
| 12 | infinity | 5.9 | air | stop |
| 13 | -55.801 | 1.49 | 1.66565 / 35.6 | element 7 |
| 14 | 57.838 | 1 | 1.60401 / 29.8 | element 8 |
| 15 | 83.214 | 9.22 | 1.883 / 40.8 | element 9 |
| 16 | -38.6 | 0.58 | air |  |
| 17 | -34.788 | 1.58 | 1.59551 / 39.2 | element 10 |
| 18 | 53.255 | 5.82 | 1.90043 / 37.4 | element 11 |
| 19 | -174.377 | 1.5 | air |  |
| 20 | 152.302 | 7.9 | 1.91082 / 35.3 | element 12 |
| 21 | -45.905 | 1.67 | 1.69895 / 30.1 | element 13 |
| 22 | 287.993 | 5.78 | air |  |
| 23 | -57.669 | 1.8 | 1.57501 / 41.5 | element 14 |
| 24 | 746.66 | 1.03 | air |  |
| 25 | 157.66 | 3.17 | 1.91082 / 35.3 | element 15 |
| 26 | -615.816 | 11.68 | air |  |
| 27 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.77855E-06 | 7.81665E-11 | 3.38477E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83 | mm | 0.332 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.19 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.61 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

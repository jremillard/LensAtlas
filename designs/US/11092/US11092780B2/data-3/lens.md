# Camera lens, 13 elements, 76 mm, f/1.3

- lens: US11092780B2/data-3
- source: US11092780B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 76
- f_number: 1.3
- half_field_deg: 15.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 13 elements and one aspheric surface. The focal length
is 76 mm at f/1.3, with a half field of 15.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.522 | 15.85 | 1.497 / 81.5 | element 1 |
| 2 | -211.61 | 2.8 | 1.65844 / 50.9 | element 2 |
| 3 | 112.574 | 22.21 | air |  |
| 4 | 51.612 | 5.35 | 1.90366 / 31.3 | element 3 |
| 5 | 98.396 | 0.4 | air |  |
| 6 | 35.386 | 8.91 | 1.497 / 81.5 | element 4 |
| 7 | 141.429 | 4.54 | air |  |
| 8 | 64.164 | 2 | 1.85478 / 24.8 | element 5, asphere |
| 9 | 25.87 | 9.23 | air |  |
| 10 | infinity | 3.95 | air | stop |
| 11 | -111.538 | 1.49 | 1.69895 / 30.1 | element 6 |
| 12 | 51.738 | 6.09 | 1.83481 / 42.7 | element 7 |
| 13 | -111.907 | 1.71 | air |  |
| 14 | -53.172 | 1.58 | 1.64769 / 33.8 | element 8 |
| 15 | 41.866 | 1 | 1.53876 / 44.7 | element 9 |
| 16 | 54.882 | 7.41 | 1.95375 / 32.3 | element 10 |
| 17 | -63.186 | 1.5 | air |  |
| 18 | 105.246 | 8.89 | 1.90043 / 37.4 | element 11 |
| 19 | -37.15 | 1.67 | 1.68893 / 31.1 | element 12 |
| 20 | 99.997 | 5.11 | air |  |
| 21 | -46.693 | 1.8 | 1.59522 / 67.7 | element 13 |
| 22 | -194.997 | 11.5 | air |  |
| 23 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -3.10311E-06 | -6.79487E-10 | 8.52139E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 76 | mm | 0.304 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.02 | mm | 0.0561 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.89 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

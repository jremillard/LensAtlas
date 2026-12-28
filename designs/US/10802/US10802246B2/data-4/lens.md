# Camera lens, 11 elements, 28.8 mm, f/1.85

- lens: US10802246B2/data-4
- source: US10802246B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.8
- f_number: 1.85
- half_field_deg: 36.91
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 11 elements and one aspheric surface. The focal length is 28.8 mm at f/1.85, with a half
field of 36.91 degrees.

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
- Half field: 36.91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -900.11 | 1 | 1.7552 / 27.5 | element 1 |
| 2 | 27.237 | 9.93 | air |  |
| 3 | 56.836 | 4.31 | 1.8515 / 40.8 | element 2 |
| 4 | -67.479 | 1.08 | air |  |
| 5 | -63.569 | 1.3 | 1.48749 / 70.2 | element 3 |
| 6 | 16.463 | 5.5 | 1.804 / 46.6 | element 4 |
| 7 | 245.867 | 6.37 | air |  |
| 8 | infinity | 2.32 | air | stop |
| 9 | 63.799 | 1.9 | 1.6968 / 55.5 | element 5 |
| 10 | -272.023 | 2.75 | air |  |
| 11 | -41.949 | 1.3 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -63.818 | 0.51 | air |  |
| 13 | -106.259 | 5.02 | 1.883 / 40.8 | element 7 |
| 14 | -11.579 | 1 | 1.85478 / 24.8 | element 8 |
| 15 | 55.726 | 6.59 | air |  |
| 16 | 143.732 | 7.32 | 1.91082 / 35.3 | element 9 |
| 17 | -33.749 | 0.95 | air |  |
| 18 | -556.059 | 3.57 | 1.72916 / 54.7 | element 10 |
| 19 | -59.257 | 8.89 | air |  |
| 20 | -29.069 | 1.7 | 1.85478 / 24.8 | element 11 |
| 21 | -132.084 | 7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -4.74741E-05 | -1.39075E-07 | 2.72538E-10 | -2.76189E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.91 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

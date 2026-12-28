# Camera lens, 14 elements, 86.49 mm, f/1.24

- lens: US11092780B2/data-2
- source: US11092780B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.49
- f_number: 1.24
- half_field_deg: 14.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 14 elements and one aspheric surface. The focal length
is 86.49 mm at f/1.24, with a half field of 14.04 degrees.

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
- Half field: 14.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.115 | 15.69 | 1.618 / 63.4 | element 1 |
| 2 | -152.895 | 3 | 1.72047 / 34.7 | element 2 |
| 3 | 113.337 | 15.35 | air |  |
| 4 | 65.863 | 5.62 | 1.92286 / 20.9 | element 3 |
| 5 | 132.242 | 0.3 | air |  |
| 6 | 40.939 | 11.07 | 1.497 / 81.5 | element 4 |
| 7 | 212.154 | 6.75 | air |  |
| 8 | 77.288 | 2.5 | 1.85478 / 24.8 | element 5, asphere |
| 9 | 28.272 | 10.51 | air |  |
| 10 | infinity | 4.47 | air | stop |
| 11 | -88.71 | 1.5 | 1.85478 / 24.8 | element 6 |
| 12 | 35.954 | 8.92 | 1.883 / 40.8 | element 7 |
| 13 | -70.824 | 2.52 | air |  |
| 14 | -48.997 | 1.7 | 1.54072 / 47.2 | element 8 |
| 15 | 57.367 | 1 | 1.60401 / 29.8 | element 9 |
| 16 | 78.562 | 6.96 | 1.95375 / 32.3 | element 10 |
| 17 | -75.388 | 1.95 | air |  |
| 18 | 205.477 | 7 | 1.95375 / 32.3 | element 11 |
| 19 | -47.148 | 2.2 | 1.62004 / 36.3 | element 12 |
| 20 | 100.153 | 5.3 | air |  |
| 21 | -52.471 | 1.65 | 1.68893 / 31.1 | element 13 |
| 22 | 245.99 | 0.2 | air |  |
| 23 | 97.12 | 3.8 | 1.90043 / 37.4 | element 14 |
| 24 | -730.839 | 12.23 | air |  |
| 25 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.32991E-06 | -2.41632E-10 | 2.73963E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.49 | mm | 0.346 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.75 | mm | 0.059 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.04 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

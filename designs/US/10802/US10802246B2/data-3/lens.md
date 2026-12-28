# Camera lens, 11 elements, 48.5 mm, f/1.85

- lens: US10802246B2/data-3
- source: US10802246B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.5
- f_number: 1.85
- half_field_deg: 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 11 elements and one aspheric surface. The focal length is 48.5 mm at f/1.85, with a half
field of 24.04 degrees.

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
- Half field: 24.04 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.041 | 1 | 1.8081 / 22.8 | element 1 |
| 2 | 38.945 | 1.48 | air |  |
| 3 | 59.345 | 3.61 | 1.8515 / 40.8 | element 2 |
| 4 | -330.015 | 4.05 | air |  |
| 5 | -95.39 | 1.3 | 1.51742 / 52.4 | element 3 |
| 6 | 21.646 | 5.57 | 1.8515 / 40.8 | element 4 |
| 7 | 104.652 | 9.09 | air |  |
| 8 | infinity | 8.29 | air | stop |
| 9 | 53.28 | 2.56 | 1.6968 / 55.5 | element 5 |
| 10 | -270.589 | 3.86 | air |  |
| 11 | -34.319 | 1.3 | 1.58313 / 59.4 | element 6, asphere |
| 12 | 92.703 | 0.94 | air |  |
| 13 | -789.653 | 7.71 | 1.883 / 40.8 | element 7 |
| 14 | -19.809 | 1 | 1.85478 / 24.8 | element 8 |
| 15 | 361.328 | 4.16 | air |  |
| 16 | 499.288 | 7.5 | 1.8515 / 40.8 | element 9 |
| 17 | -33.275 | 0.95 | air |  |
| 18 | 260.676 | 3.54 | 1.788 / 47.4 | element 10 |
| 19 | -101.202 | 9.59 | air |  |
| 20 | -46.494 | 1.7 | 1.5927 / 35.3 | element 11 |
| 21 | 100.606 | 15.796132 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.85554E-05 | -1.50488E-08 | -5.66749E-11 | 2.00278E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.5 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.04 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.8 | mm | 0.0632 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.

# Wide-angle lens, 16 elements, 13 mm, f/2.7

- lens: US9086560B2/example-3
- source: US9086560B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13
- f_number: 2.7
- half_field_deg: 45.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image projection
apparatus including the same". It has 16 elements and 2 aspheric surfaces. The focal length is 13 mm
at f/2.7, with a half field of 45.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 847.458 | 3 | 1.651 / 56.2 | element 1, asphere |
| 2 | 28.102 | 13.6 | air |  |
| 3 | 63.747 | 3 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 36.375 | 10.66 | air |  |
| 5 | -86.215 | 1.8 | 1.59522 / 67.7 | element 3 |
| 6 | 119.429 | 9.23 | air |  |
| 7 | -44.775 | 2 | 1.92286 / 18.9 | element 4 |
| 8 | 1714.442 | 8.42 | 1.65412 / 39.7 | element 5 |
| 9 | -33.074 | 26.4 | air |  |
| 10 | 197.128 | 5.33 | 1.72825 / 28.5 | element 6 |
| 11 | -72.257 | 33.64 | air |  |
| 12 | 29.603 | 3.08 | 1.80809 / 22.8 | element 7 |
| 13 | 185.07 | 0.65 | air |  |
| 14 | -407.908 | 1.6 | 1.7725 / 49.6 | element 8 |
| 15 | 31.864 | 8.85 | air |  |
| 16 | -75.223 | 3.59 | 1.48749 / 70.2 | element 9 |
| 17 | -17.417 | 1.6 | 1.883 / 40.8 | element 10 |
| 18 | -24.703 | 1.3 | air |  |
| 19 | infinity | 5.72 | air | stop |
| 20 | 87.982 | 1.6 | 1.85026 / 32.3 | element 11 |
| 21 | 17.503 | 7.94 | 1.51633 / 64.1 | element 12 |
| 22 | -17.841 | 1.26 | air |  |
| 23 | -16.468 | 1.6 | 1.85026 / 32.3 | element 13 |
| 24 | 49.812 | 6.27 | 1.51633 / 64.1 | element 14 |
| 25 | -33.178 | 4.38 | air |  |
| 26 | 598.893 | 9.69 | 1.43875 / 94.9 | element 15 |
| 27 | -23.442 | 0.5 | air |  |
| 28 | 397.652 | 3.3 | 1.80809 / 22.8 | element 16 |
| 29 | -109.486 | 2.75 | air |  |
| 30 | infinity | 37.84 | 1.51633 / 64.1 |  |
| 31 | infinity | 19.5 | 1.80518 / 25.4 |  |
| 32 | infinity | 7.115291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.36304E-05 | -1.77502E-08 | 2.19429E-11 | -1.54325E-14 | 5.27346E-18 |
| 3 | 0 | -1.34503E-05 | 8.2944E-09 | -8.27574E-13 | -2.30687E-14 | 2.89696E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13 | mm | 0.052 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 45.66 | mm | 0.183 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.2 deg | 13.1 | mm | 0.262 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

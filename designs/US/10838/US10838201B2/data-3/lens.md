# Camera lens, 15 elements, 49.66 mm, f/1.24

- lens: US10838201B2/data-3
- source: US10838201B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.66
- f_number: 1.24
- half_field_deg: 23.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 15 elements and 4 aspheric surfaces. The focal length is 49.66 mm at f/1.24, with a half
field of 23.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.541 | 6.85 | 1.804 / 46.58 | element 1 |
| 2 | -51.775 | 1.5 | 1.738 / 32.26 | element 2 |
| 3 | 56.579 | 0.2 | air |  |
| 4 | 33.983 | 7.65 | 1.95375 / 32.32 | element 3 |
| 5 | 191.944 | 0.4 | air |  |
| 6 | 36.354 | 1.4 | 1.65412 / 39.68 | element 4, asphere |
| 7 | 23.649 | 9.58 | air |  |
| 8 | -80.008 | 1.3 | 1.66565 / 35.64 | element 5 |
| 9 | 39.501 | 5.15 | 2.001 / 29.13 | element 6 |
| 10 | -883.91 | 2.04 | air |  |
| 11 | infinity | 4.14 | air | stop |
| 12 | -70.654 | 8.52 | 1.59522 / 67.74 | element 7 |
| 13 | -19.484 | 1.2 | 1.738 / 32.26 | element 8 |
| 14 | 317.429 | 0.2 | air |  |
| 15 | 68.67 | 9.16 | 1.76385 / 48.51 | element 9 |
| 16 | -36.752 | 1.3 | 1.66565 / 35.64 | element 10 |
| 17 | 128.305 | 1.21 | air |  |
| 18 | 177.452 | 7.4 | 1.883 / 40.76 | element 11, asphere |
| 19 | -48.513 | 1 | air | asphere |
| 20 | 58.02 | 9.9 | 1.883 / 40.76 | element 12 |
| 21 | -44.927 | 1.43 | 1.66565 / 35.64 | element 13 |
| 22 | 42.504 | 7.2 | air |  |
| 23 | -47.989 | 1.4 | 1.6134 / 44.27 | element 14 |
| 24 | 65.04 | 5 | 1.854 / 40.38 | element 15 |
| 25 | -233.207 | 13.5 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.2126E-06 | -3.55131E-09 | -8.76822E-12 | 8.3978E-15 |
| 18 | 0 | -4.66481E-06 | -2.24063E-09 | -2.58094E-12 | 1.31311E-15 |
| 19 | 0 | -1.33031E-06 | -2.62278E-09 | -1.55136E-12 | 0 |
| 25 | 0 | 3.57096E-06 | 5.74477E-10 | 1.72057E-12 | 2.16305E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.66 | mm | 0.199 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.5 | mm | 0.054 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.54 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

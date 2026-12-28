# Camera lens, 15 elements, 51.09 mm, f/1.24

- lens: US10838201B2/data-4
- source: US10838201B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.09
- f_number: 1.24
- half_field_deg: 22.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 15 elements and 4 aspheric surfaces. The focal length is 51.09 mm at f/1.24, with a half
field of 22.95 degrees.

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
- Half field: 22.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.022 | 9.4 | 1.804 / 46.58 | element 1, asphere |
| 2 | -73.65 | 1.2 | 1.68893 / 31.07 | element 2 |
| 3 | 43.632 | 0.2 | air |  |
| 4 | 36.292 | 7.5 | 2.001 / 29.13 | element 3 |
| 5 | 306.885 | 0.5 | air |  |
| 6 | 82.008 | 1.2 | 1.65412 / 39.68 | element 4 |
| 7 | 21.343 | 7.45 | air |  |
| 8 | -226.135 | 1.34 | 1.66565 / 35.64 | element 5 |
| 9 | 34.586 | 5.56 | 1.95375 / 32.32 | element 6 |
| 10 | 200.51 | 2 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | -206.999 | 9.5 | 1.59522 / 67.74 | element 7 |
| 13 | -20.984 | 1.29 | 1.738 / 32.26 | element 8 |
| 14 | 105.525 | 0.44 | air |  |
| 15 | 66.67 | 7.29 | 1.76385 / 48.51 | element 9 |
| 16 | -39.441 | 1.28 | 1.65412 / 39.68 | element 10 |
| 17 | 151.359 | 1.4 | air |  |
| 18 | 229.711 | 7.1 | 1.883 / 40.8 | element 11, asphere |
| 19 | -47.868 | 0.3 | air | asphere |
| 20 | 77.851 | 8.5 | 1.883 / 40.8 | element 12 |
| 21 | -42.153 | 1.2 | 1.59551 / 39.24 | element 13 |
| 22 | 49.261 | 6.5 | air |  |
| 23 | -68.406 | 1.2 | 1.66565 / 35.64 | element 14 |
| 24 | 44.331 | 6.8 | 1.854 / 40.38 | element 15 |
| 25 | -213.325 | 16.85 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.18603E-06 | -3.97854E-09 | 1.11659E-11 | -1.80729E-14 | 1.15111E-17 |
| 18 | 0 | -4.85779E-06 | 3.34976E-08 | -1.52805E-10 | 4.34636E-13 | -2.58798E-16 |
| 19 | 0 | -1.85392E-06 | 1.25294E-08 | -1.28774E-11 | -3.75332E-14 | 3.47067E-16 |
| 25 | 0 | 6.09163E-06 | -2.63325E-08 | 1.09898E-10 | -2.20659E-13 | 1.78857E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.09 | mm | 0.204 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.85 | mm | 0.0674 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.95 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

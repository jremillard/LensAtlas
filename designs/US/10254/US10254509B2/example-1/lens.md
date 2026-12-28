# Camera lens, 15 elements, 24.5 mm, f/1.47

- lens: US10254509B2/example-1
- source: US10254509B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.5
- f_number: 1.47
- half_field_deg: 41.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image pickup lens". It has 15 elements and 7
aspheric surfaces. The focal length is 24.5 mm at f/1.47, with a half field of 41.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.575 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 23.379 | 10.29 | air |  |
| 3 | 69.124 | 2 | 1.437 / 95.1 | element 2 |
| 4 | 23.655 | 6.3 | air | asphere |
| 5 | 132.142 | 5.16 | 1.92119 / 23.96 | element 3 |
| 6 | -67.47 | 1.5 | 1.59282 / 68.63 | element 4 |
| 7 | 135.429 | 11.89 | air |  |
| 8 | -49.057 | 1.5 | 1.85478 / 24.8 | element 5 |
| 9 | 98.906 | 0.2 | air |  |
| 10 | 44.692 | 4.73 | 1.72903 / 54.04 | element 6, asphere |
| 11 | -290.424 | 0.4 | air |  |
| 12 | 441.015 | 6.77 | 1.883 / 40.8 | element 7 |
| 13 | -37.94 | 6.86 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -434.533 | 7.58 | 1.497 / 81.61 | element 8 |
| 16 | -20.345 | 1.5 | 1.85478 / 24.8 | element 9 |
| 17 | 142.167 | 3.4 | air |  |
| 18 | -58.386 | 5.87 | 1.94595 / 17.98 | element 10 |
| 19 | -31.925 | 3.56 | air |  |
| 20 | 34.146 | 12.39 | 1.53071 / 55.69 | element 11, asphere |
| 21 | -42.385 | 2 | air | asphere |
| 22 | -97.356 | 3.03 | 1.437 / 95.1 | element 12, asphere |
| 23 | -42.327 | 0.2 | air | asphere |
| 24 | 39.142 | 1.5 | 1.85478 / 24.8 | element 13 |
| 25 | 23.246 | 10.54 | air |  |
| 26 | -40.795 | 1.5 | 1.63493 / 23.9 | element 14, asphere |
| 27 | -334.124 | 0.2 | air |  |
| 28 | 49.762 | 4.16 | 1.92119 / 23.96 | element 15 |
| 29 | 154.193 | 12.96 | air |  |
| 30 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.06007E-05 | -5.13684E-09 | -1.40909E-11 |
| 10 | 0 | -1.09299E-05 | 6.94094E-09 | -1.57038E-12 |
| 20 | 0 | -6.38321E-06 | -1.98388E-09 | -8.24194E-13 |
| 21 | 0 | 2.52998E-06 | -7.21128E-09 | 6.65254E-12 |
| 22 | 0 | 2.43954E-06 | 3.15606E-09 | -3.12737E-11 |
| 23 | 0 | 4.36025E-06 | 1.26937E-08 | -3.6655E-11 |
| 26 | 0 | -1.35451E-05 | -4.65037E-09 | -3.5202E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5 | mm | 0.098 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.44 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
